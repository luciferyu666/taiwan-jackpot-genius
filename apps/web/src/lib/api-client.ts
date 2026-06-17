import type { ApiErrorResponse, ApiResponse } from "@taiwan-jackpot-genius/shared";

import { apiBaseUrl } from "./env";

export class ApiClientError extends Error {
  readonly status: number;
  readonly payload: ApiErrorResponse | null;

  constructor(status: number, payload: ApiErrorResponse | null) {
    super(payload?.detail ?? `API request failed with status ${status}`);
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
  const response = await fetch(buildApiUrl(path), {
    ...init,
    method: "GET",
    headers: {
      Accept: "application/json",
      ...init.headers,
    },
  });

  const payload = (await response.json()) as ApiResponse<T>;

  if (!response.ok) {
    const errorPayload =
      typeof payload === "object" && payload !== null && "detail" in payload
        ? (payload as ApiErrorResponse)
        : null;
    throw new ApiClientError(response.status, errorPayload);
  }

  return payload;
}
