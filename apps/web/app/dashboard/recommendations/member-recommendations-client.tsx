"use client";

import type {
  AuthLoginRequest,
  AuthRegisterRequest,
  AuthTokenResponse,
  LotteryGameCode,
  LotteryGameConfig,
  RecommendationRecordResponse,
  RecommendationRequest,
  RecommendationResponse,
  UserProfileResponse,
} from "@taiwan-jackpot-genius/shared";
import type { FormEvent } from "react";
import { useCallback, useEffect, useMemo, useState } from "react";

import { ApiClientError, apiGetJson, apiPostJson } from "@/src/lib/api-client";
import lotteryGamesJson from "../../../../../packages/shared/config/lottery-games.json";

type AuthMode = "login" | "register";

interface AuthSession {
  readonly accessToken: string;
  readonly tokenType: "bearer";
  readonly expiresIn: number;
  readonly user: UserProfileResponse;
  readonly savedAt: string;
}

const sessionStorageKey = "tjg.member.session.v1";
const defaultGameCode: LotteryGameCode = "lotto649";
const lotteryGames = lotteryGamesJson as readonly LotteryGameConfig[];

export function MemberRecommendationsClient() {
  const [authMode, setAuthMode] = useState<AuthMode>("login");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [displayName, setDisplayName] = useState("");
  const [ageConfirmed, setAgeConfirmed] = useState(false);
  const [termsAccepted, setTermsAccepted] = useState(false);
  const [session, setSession] = useState<AuthSession | null>(null);
  const [records, setRecords] = useState<readonly RecommendationRecordResponse[]>([]);
  const [lastBatch, setLastBatch] = useState<RecommendationResponse | null>(null);
  const [gameCode, setGameCode] = useState<LotteryGameCode>(defaultGameCode);
  const [count, setCount] = useState(2);
  const [targetDrawNo, setTargetDrawNo] = useState("");
  const [disclaimerAccepted, setDisclaimerAccepted] = useState(false);
  const [authStatus, setAuthStatus] = useState<string | null>(null);
  const [recordStatus, setRecordStatus] = useState<string | null>(null);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [isAuthenticating, setIsAuthenticating] = useState(false);
  const [isLoadingRecords, setIsLoadingRecords] = useState(false);
  const [isGenerating, setIsGenerating] = useState(false);

  const selectedGame = useMemo(
    () => getGameConfig(gameCode),
    [gameCode],
  );

  const loadRecords = useCallback(async (token: string) => {
    setIsLoadingRecords(true);
    setRecordStatus("正在讀取推薦紀錄");
    setErrorMessage(null);

    try {
      const nextRecords = await apiGetJson<RecommendationRecordResponse[]>(
        "/api/recommendations/me?limit=20",
        {
          headers: authorizationHeader(token),
        },
      );
      setRecords(nextRecords);
      setRecordStatus(
        nextRecords.length === 0
          ? "目前沒有已保存的推薦紀錄"
          : `已載入 ${nextRecords.length} 筆推薦紀錄`,
      );
    } catch (error) {
      const message = errorToMessage(error);
      setErrorMessage(message);
      setRecordStatus("推薦紀錄讀取失敗");
      if (error instanceof ApiClientError && error.status === 401) {
        clearSavedSession();
        setSession(null);
        setRecords([]);
        setAuthStatus("登入已失效，請重新登入");
      }
    } finally {
      setIsLoadingRecords(false);
    }
  }, []);

  useEffect(() => {
    const restoredSession = readSavedSession();
    if (restoredSession === null) {
      return;
    }

    const timer = window.setTimeout(() => {
      setSession(restoredSession);
      setAuthStatus(`已恢復 ${restoredSession.user.email} 的本機工作階段`);
      void loadRecords(restoredSession.accessToken);
    }, 0);

    return () => window.clearTimeout(timer);
  }, [loadRecords]);

  async function handleAuthSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setIsAuthenticating(true);
    setErrorMessage(null);
    setAuthStatus(authMode === "login" ? "登入中" : "註冊中");

    try {
      const response =
        authMode === "login"
          ? await apiPostJson<AuthTokenResponse, AuthLoginRequest>(
              "/api/auth/login",
              {
                email,
                password,
              },
            )
          : await apiPostJson<AuthTokenResponse, AuthRegisterRequest>(
              "/api/auth/register",
              {
                email,
                password,
                displayName: displayName.trim() || null,
                ageConfirmed,
                termsAccepted,
              },
            );
      const nextSession = saveSession(response);
      setSession(nextSession);
      setPassword("");
      setAuthStatus(`已登入 ${response.user.email}`);
      await loadRecords(response.accessToken);
    } catch (error) {
      setErrorMessage(errorToMessage(error));
      setAuthStatus(authMode === "login" ? "登入失敗" : "註冊失敗");
    } finally {
      setIsAuthenticating(false);
    }
  }

  async function handleGenerateSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (session === null) {
      setErrorMessage("請先登入會員帳號。");
      return;
    }

    setIsGenerating(true);
    setErrorMessage(null);
    setRecordStatus("正在產生並保存推薦");

    const payload: RecommendationRequest = {
      gameCode,
      strategy: "balanced",
      count,
      targetDrawNo: targetDrawNo.trim() || null,
      disclaimerAccepted,
    };

    try {
      const response = await apiPostJson<RecommendationResponse, RecommendationRequest>(
        "/api/recommendations",
        payload,
        {
          headers: authorizationHeader(session.accessToken),
        },
      );
      setLastBatch(response);
      setRecordStatus("推薦已保存到會員紀錄");
      await loadRecords(session.accessToken);
    } catch (error) {
      setErrorMessage(errorToMessage(error));
      setRecordStatus("推薦產生或保存失敗");
    } finally {
      setIsGenerating(false);
    }
  }

  function handleSignOut() {
    clearSavedSession();
    setSession(null);
    setRecords([]);
    setLastBatch(null);
    setAuthStatus("已登出本機工作階段");
    setRecordStatus(null);
  }

  return (
    <>
      <section className="member-title-band" aria-labelledby="member-title">
        <div>
          <p className="eyebrow">Member workspace</p>
          <h1 id="member-title">會員推薦紀錄</h1>
          <p>
            登入後產生推薦，系統會保存號碼、策略、模型版本、理由與聲明接受狀態，
            方便日後追蹤與對獎。
          </p>
        </div>
        <div className="member-status-strip" aria-live="polite">
          <span>{session === null ? "尚未登入" : "會員工作階段啟用"}</span>
          <strong>{session?.user.role ?? "guest"}</strong>
        </div>
      </section>

      <section className="member-grid" aria-label="會員推薦紀錄工作區">
        <section className="member-panel auth-panel" aria-labelledby="auth-title">
          <div className="panel-heading">
            <p className="eyebrow">Account</p>
            <h2 id="auth-title">帳號</h2>
          </div>

          {session === null ? (
            <form className="member-form" onSubmit={handleAuthSubmit}>
              <div className="segmented-control" aria-label="登入或註冊">
                <button
                  aria-pressed={authMode === "login"}
                  className={authMode === "login" ? "active" : ""}
                  onClick={() => setAuthMode("login")}
                  type="button"
                >
                  登入
                </button>
                <button
                  aria-pressed={authMode === "register"}
                  className={authMode === "register" ? "active" : ""}
                  onClick={() => setAuthMode("register")}
                  type="button"
                >
                  註冊
                </button>
              </div>
              <label>
                <span>Email</span>
                <input
                  autoComplete="email"
                  inputMode="email"
                  onChange={(event) => setEmail(event.target.value)}
                  required
                  type="email"
                  value={email}
                />
              </label>
              <label>
                <span>密碼</span>
                <input
                  autoComplete={
                    authMode === "login" ? "current-password" : "new-password"
                  }
                  minLength={8}
                  onChange={(event) => setPassword(event.target.value)}
                  required
                  type="password"
                  value={password}
                />
              </label>
              {authMode === "register" ? (
                <>
                  <label>
                    <span>顯示名稱</span>
                    <input
                      autoComplete="nickname"
                      onChange={(event) => setDisplayName(event.target.value)}
                      type="text"
                      value={displayName}
                    />
                  </label>
                  <label className="checkbox-row">
                    <input
                      checked={ageConfirmed}
                      onChange={(event) => setAgeConfirmed(event.target.checked)}
                      type="checkbox"
                    />
                    <span>我已年滿 18 歲。</span>
                  </label>
                  <label className="checkbox-row">
                    <input
                      checked={termsAccepted}
                      onChange={(event) => setTermsAccepted(event.target.checked)}
                      type="checkbox"
                    />
                    <span>我理解本服務不販售、不代購彩券，推薦不保證中獎。</span>
                  </label>
                </>
              ) : null}
              <button className="primary-action solid-action" disabled={isAuthenticating}>
                {isAuthenticating ? "處理中" : authMode === "login" ? "登入" : "建立帳號"}
              </button>
            </form>
          ) : (
            <div className="member-profile">
              <dl>
                <div>
                  <dt>Email</dt>
                  <dd>{session.user.email}</dd>
                </div>
                <div>
                  <dt>名稱</dt>
                  <dd>{session.user.displayName ?? "未設定"}</dd>
                </div>
                <div>
                  <dt>角色</dt>
                  <dd>{session.user.role}</dd>
                </div>
              </dl>
              <button className="secondary-action" onClick={handleSignOut} type="button">
                登出
              </button>
            </div>
          )}

          {authStatus !== null ? <p className="panel-status">{authStatus}</p> : null}
        </section>

        <section className="member-panel generator-panel" aria-labelledby="generate-title">
          <div className="panel-heading">
            <p className="eyebrow">Saved recommendation</p>
            <h2 id="generate-title">產生並保存</h2>
          </div>
          <form className="member-form generator-form" onSubmit={handleGenerateSubmit}>
            <label>
              <span>遊戲</span>
              <select
                onChange={(event) => setGameCode(event.target.value as LotteryGameCode)}
                value={gameCode}
              >
                {lotteryGames.map((game) => (
                  <option key={game.code} value={game.code}>
                    {game.name}
                  </option>
                ))}
              </select>
            </label>
            <div className="inline-fields">
              <label>
                <span>組數</span>
                <input
                  max={10}
                  min={1}
                  onChange={(event) => setCount(Number(event.target.value))}
                  type="number"
                  value={count}
                />
              </label>
              <label>
                <span>目標期別</span>
                <input
                  onChange={(event) => setTargetDrawNo(event.target.value)}
                  placeholder="可留空"
                  type="text"
                  value={targetDrawNo}
                />
              </label>
            </div>
            <div className="game-rule-note">
              <span>{selectedGame.name}</span>
              <p>
                主區 {selectedGame.mainPool.minValue}-{selectedGame.mainPool.maxValue}，
                選 {selectedGame.mainPool.pickCount} 號
                {selectedGame.specialPool === null
                  ? ""
                  : `；${selectedGame.specialPool.name} ${selectedGame.specialPool.minValue}-${selectedGame.specialPool.maxValue}`}
              </p>
            </div>
            <label className="checkbox-row">
              <input
                checked={disclaimerAccepted}
                onChange={(event) => setDisclaimerAccepted(event.target.checked)}
                type="checkbox"
              />
              <span>
                我理解推薦僅依歷史資料、統計特徵與規則產生，彩券開獎具有隨機性。
              </span>
            </label>
            <button
              className="primary-action solid-action"
              disabled={session === null || !disclaimerAccepted || isGenerating}
            >
              {isGenerating ? "保存中" : "產生推薦"}
            </button>
          </form>

          {lastBatch !== null ? (
            <div className="latest-batch" aria-label="最新產生推薦">
              <h3>最新推薦</h3>
              {lastBatch.recommendations.map((item, index) => (
                <NumberTicket
                  key={`${lastBatch.gameCode}-${index}`}
                  mainNumbers={item.mainNumbers}
                  specialNumbers={item.specialNumbers}
                  meta={`score ${item.score.toFixed(2)} / ${lastBatch.modelVersion}`}
                />
              ))}
              <p>{lastBatch.disclaimer}</p>
            </div>
          ) : null}
        </section>

        <section className="member-panel records-panel" aria-labelledby="records-title">
          <div className="panel-heading records-heading">
            <div>
              <p className="eyebrow">History</p>
              <h2 id="records-title">我的推薦紀錄</h2>
            </div>
            <button
              className="secondary-action"
              disabled={session === null || isLoadingRecords}
              onClick={() => {
                if (session !== null) {
                  void loadRecords(session.accessToken);
                }
              }}
              type="button"
            >
              重新整理
            </button>
          </div>

          {recordStatus !== null ? <p className="panel-status">{recordStatus}</p> : null}
          {errorMessage !== null ? (
            <p className="error-message" role="alert">
              {errorMessage}
            </p>
          ) : null}

          {session === null ? (
            <div className="empty-state">
              <h3>請先登入</h3>
              <p>會員推薦紀錄只顯示目前登入帳號自己的資料。</p>
            </div>
          ) : isLoadingRecords ? (
            <div className="record-list" aria-label="載入中的推薦紀錄">
              <div className="record-skeleton" />
              <div className="record-skeleton" />
            </div>
          ) : records.length === 0 ? (
            <div className="empty-state">
              <h3>尚無紀錄</h3>
              <p>產生推薦並接受聲明後，紀錄會出現在這裡。</p>
            </div>
          ) : (
            <div className="record-list">
              {records.map((record) => (
                <article className="record-row" key={record.id}>
                  <div className="record-meta">
                    <strong>{gameName(record.gameCode)}</strong>
                    <span>{formatDateTime(record.createdAt)}</span>
                    <span>{record.modelVersion}</span>
                  </div>
                  <NumberTicket
                    mainNumbers={record.mainNumbers}
                    meta={`score ${record.score.toFixed(2)} / ${record.strategy}`}
                    specialNumbers={record.specialNumbers}
                  />
                  <p>{record.explanation[0] ?? record.disclaimer}</p>
                </article>
              ))}
            </div>
          )}
        </section>
      </section>

      <section className="disclaimer-banner" aria-label="會員推薦重要提醒">
        <strong>重要提醒</strong>
        <p>
          推薦紀錄是會員自己的歷史操作紀錄，不代表未來開獎結果，也不保證中獎。
          請保護帳號資訊，勿與他人共用登入 token；此 MVP 尚未包含 refresh token、
          登出撤銷、密碼重設與 production rate limiting。
        </p>
      </section>
    </>
  );
}

function NumberTicket({
  mainNumbers,
  specialNumbers,
  meta,
}: {
  readonly mainNumbers: readonly number[];
  readonly specialNumbers: readonly number[] | null;
  readonly meta: string;
}) {
  return (
    <div className="number-ticket">
      <div className="number-set compact-number-set" aria-label="推薦號碼">
        {mainNumbers.map((number) => (
          <span className="number-ball" key={number}>
            {number.toString().padStart(2, "0")}
          </span>
        ))}
        {specialNumbers?.map((number) => (
          <span className="number-ball number-ball-special" key={`special-${number}`}>
            {number.toString().padStart(2, "0")}
          </span>
        ))}
      </div>
      <span>{meta}</span>
    </div>
  );
}

function authorizationHeader(token: string): HeadersInit {
  return {
    Authorization: `Bearer ${token}`,
  };
}

function saveSession(response: AuthTokenResponse): AuthSession {
  const nextSession: AuthSession = {
    ...response,
    savedAt: new Date().toISOString(),
  };
  sessionStorage.setItem(sessionStorageKey, JSON.stringify(nextSession));
  return nextSession;
}

function readSavedSession(): AuthSession | null {
  const rawValue = sessionStorage.getItem(sessionStorageKey);
  if (rawValue === null) {
    return null;
  }

  try {
    const parsed = JSON.parse(rawValue) as Partial<AuthSession>;
    if (
      typeof parsed.accessToken !== "string" ||
      parsed.tokenType !== "bearer" ||
      parsed.user === undefined
    ) {
      clearSavedSession();
      return null;
    }

    return parsed as AuthSession;
  } catch {
    clearSavedSession();
    return null;
  }
}

function clearSavedSession() {
  sessionStorage.removeItem(sessionStorageKey);
}

function errorToMessage(error: unknown): string {
  if (error instanceof ApiClientError) {
    return error.message;
  }
  if (error instanceof Error) {
    return error.message;
  }
  return "發生未知錯誤。";
}

function gameName(code: LotteryGameCode): string {
  return lotteryGames.find((game) => game.code === code)?.name ?? code;
}

function formatDateTime(value: string): string {
  return new Intl.DateTimeFormat("zh-TW", {
    dateStyle: "medium",
    timeStyle: "short",
  }).format(new Date(value));
}

function getGameConfig(code: LotteryGameCode): LotteryGameConfig {
  const configuredGame = lotteryGames.find((game) => game.code === code);
  if (configuredGame !== undefined) {
    return configuredGame;
  }

  const fallbackGame = lotteryGames[0];
  if (fallbackGame === undefined) {
    throw new Error("Lottery game configuration is empty.");
  }
  return fallbackGame;
}
