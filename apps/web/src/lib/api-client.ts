import type {
  ApiErrorResponse,
  ApiResponse,
  ApiValidationErrorResponse,
} from "@taiwan-jackpot-genius/shared";

import { apiBaseUrl } from "./env";

export class ApiClientError extends Error {
  readonly status: number;
  readonly payload: ApiErrorResponse | ApiValidationErrorResponse | null;

  constructor(
    status: number,
    payload: ApiErrorResponse | ApiValidationErrorResponse | null,
  ) {
    super(errorMessageFromPayload(status, payload));
    this.name = "ApiClientError";
    this.status = status;
    this.payload = payload;
  }
}

export function buildApiUrl(path: string): string {
  const normalizedPath = path.startsWith("/") ? path : `/${path}`;

  return new URL(normalizedPath, apiBaseUrl).toString();
}

export async function apiGet<T>(
  path: string,
  init: RequestInit = {},
): Promise<ApiResponse<T>> {
  return apiGetJson<T>(path, init);
}

export async function apiGetJson<T>(
  path: string,
  init: RequestInit = {},
): Promise<T> {
  const response = await fetch(buildApiUrl(path), {
    ...init,
    method: "GET",
    headers: {
      Accept: "application/json",
      ...init.headers,
    },
  });

  return parseJsonResponse<T>(response);
}

export async function apiPostJson<TResponse, TBody extends object>(
  path: string,
  body: TBody,
  init: RequestInit = {},
): Promise<TResponse> {
  const response = await fetch(buildApiUrl(path), {
    ...init,
    method: "POST",
    headers: {
      Accept: "application/json",
      "Content-Type": "application/json",
      ...init.headers,
    },
    body: JSON.stringify(body),
  });

  return parseJsonResponse<TResponse>(response);
}

async function parseJsonResponse<T>(response: Response): Promise<T> {
  const payload = (await response.json()) as ApiResponse<T>;

  if (!response.ok) {
    const errorPayload =
      typeof payload === "object" && payload !== null && "detail" in payload
        ? (payload as ApiErrorResponse | ApiValidationErrorResponse)
        : null;
    throw new ApiClientError(response.status, errorPayload);
  }

  return payload as T;
}

function errorMessageFromPayload(
  status: number,
  payload: ApiErrorResponse | ApiValidationErrorResponse | null,
): string {
  if (payload === null) {
    return `API request failed with status ${status}`;
  }
  if (typeof payload.detail === "string") {
    return payload.detail;
  }
  return payload.detail.map((item) => item.msg).join("；") || "API validation failed.";
}
