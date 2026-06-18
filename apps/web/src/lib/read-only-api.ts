import type {
  GameRuleResponse,
  GameStatsResponse,
  LotteryDrawResponse,
  LotteryGameCode,
} from "@taiwan-jackpot-genius/shared";

import { apiGetJson } from "./api-client";

export function getReadOnlyGames(init: RequestInit = {}) {
  return apiGetJson<GameRuleResponse[]>("/api/games", readOnlyInit(init));
}

export function getReadOnlyGame(gameCode: LotteryGameCode, init: RequestInit = {}) {
  return apiGetJson<GameRuleResponse>(`/api/games/${gameCode}`, readOnlyInit(init));
}

export function getReadOnlyGameStats(
  gameCode: LotteryGameCode,
  query: { readonly limit?: number; readonly top?: number } = {},
  init: RequestInit = {},
) {
  const params = new URLSearchParams();
  if (query.limit !== undefined) {
    params.set("limit", query.limit.toString());
  }
  if (query.top !== undefined) {
    params.set("top", query.top.toString());
  }
  const suffix = params.size > 0 ? `?${params.toString()}` : "";

  return apiGetJson<GameStatsResponse>(
    `/api/games/${gameCode}/stats${suffix}`,
    readOnlyInit(init),
  );
}

export function getReadOnlyGameDraws(
  gameCode: LotteryGameCode,
  query: { readonly drawNo?: string; readonly limit?: number } = {},
  init: RequestInit = {},
) {
  const params = new URLSearchParams();
  if (query.drawNo !== undefined && query.drawNo.length > 0) {
    params.set("drawNo", query.drawNo);
  }
  if (query.limit !== undefined) {
    params.set("limit", query.limit.toString());
  }
  const suffix = params.size > 0 ? `?${params.toString()}` : "";

  return apiGetJson<LotteryDrawResponse[]>(
    `/api/games/${gameCode}/draws${suffix}`,
    readOnlyInit(init),
  );
}

function readOnlyInit(init: RequestInit): RequestInit {
  const headers = new Headers(init.headers);
  headers.delete("Authorization");

  return {
    ...init,
    headers,
  };
}
