import { spawn } from "node:child_process";

const host = process.env.HOSTNAME || process.env.WEB_HOST || "127.0.0.1";
const port = process.env.PORT || process.env.WEB_PORT || "13000";

const child = spawn(
  "next",
  ["dev", "--hostname", host, "--port", port],
  {
    stdio: "inherit",
    shell: process.platform === "win32",
  },
);

child.on("error", (error) => {
  console.error(error);
  process.exit(1);
});

child.on("exit", (code) => {
  process.exit(code ?? 1);
});
