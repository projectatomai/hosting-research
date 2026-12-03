import type { RepoDO } from './repo';
export interface Env {
  DB: D1Database;
  REPO: DurableObjectNamespace<RepoDO>;
  IP_SALT?: string;
}
