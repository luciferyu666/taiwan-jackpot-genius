import { existsSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { spawnSync } from "node:child_process";

const webDir = join(process.cwd(), "apps", "web");
const packageJsonPath = join(webDir, "package.json");

if (!existsSync(packageJsonPath)) {
  console.log("apps/web is not scaffolded yet; frontend lint skipped for current stage.");
  process.exit(0);
}

const packageJson = JSON.parse(readFileSync(packageJsonPath, "utf8"));

if (!packageJson.scripts?.lint) {
  console.error("apps/web/package.json exists but does not define a lint script.");
  process.exit(1);
}

const result = spawnSync("npm", ["run", "lint", "--prefix", webDir], {
  stdio: "inherit",
  shell: process.platform === "win32",
});

process.exit(result.status ?? 1);
