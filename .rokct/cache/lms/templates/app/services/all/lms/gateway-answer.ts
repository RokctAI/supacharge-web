/*
 * Copyright (c) 2026 ROKCT INTELLIGENCE (PTY) LTD
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU Affero General Public License as published
 * by the Free Software Foundation, version 3.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
 * GNU Affero General Public License for more details.
 *
 * You should have received a copy of the GNU Affero General Public License
 * along with this program. If not, see <https://www.gnu.org/licenses/>.
 */

import {
  PLATFORM_GATEWAY_PATH,
  resolveTenantBaseUrl,
} from "@/app/services/base/platform-gateway";

/**
 * One call through the platform gateway whose refusal is read, not only
 * counted: base's platformCall answers a refused call with its status alone,
 * and a parent has to be told whether it was the code or the password.
 */
export interface GatewayAnswer {
  ok: boolean;
  /** The HTTP status; 0 when the server could not be reached. */
  status: number;
  /** What the command answered (the gateway's `message`). */
  data: any;
  /** The server's own line for a refusal. */
  error: string | null;
}

export async function gatewayAnswer(
  cmd: string,
  payload: Record<string, unknown>,
  { baseUrl, authorization }: { baseUrl?: string; authorization?: string } = {},
): Promise<GatewayAnswer> {
  const site = await resolveTenantBaseUrl({ baseUrl, session: null });
  if (!site) return { ok: false, status: 0, data: null, error: null };
  try {
    const res = await fetch(`${site}${PLATFORM_GATEWAY_PATH}`, {
      method: "POST",
      cache: "no-store",
      signal: AbortSignal.timeout(10000),
      headers: {
        "Content-Type": "application/json",
        ...(authorization ? { Authorization: authorization } : {}),
      },
      body: JSON.stringify({ cmd, payload }),
    });
    const body = await res.json().catch(() => null);
    return {
      ok: res.ok,
      status: res.status,
      data: body?.message ?? null,
      error: typeof body?.error === "string" ? body.error : null,
    };
  } catch (error) {
    console.error(`[lms] ${cmd} did not reach the server:`, error);
    return { ok: false, status: 0, data: null, error: null };
  }
}
