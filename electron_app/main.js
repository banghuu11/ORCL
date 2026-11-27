const { app, BrowserWindow } = require("electron");
const path = require("path");
const http = require("http");
const { spawn } = require("child_process");

const BACKEND_DIR = path.resolve(__dirname, "../app/backend");
const PYTHON_BIN = path.resolve(__dirname, "../.venv/bin/python");
const APP_URL = "http://127.0.0.1:8010";

let backendProc = null;
let mainWindow = null;

function checkBackendReady() {
  return new Promise((resolve) => {
    const req = http.get(`${APP_URL}/api/overview`, (res) => {
      res.resume();
      resolve(res.statusCode === 200);
    });
    req.on("error", () => resolve(false));
    req.setTimeout(1000, () => {
      req.destroy();
      resolve(false);
    });
  });
}

async function waitForBackend(maxRetries = 25) {
  for (let i = 0; i < maxRetries; i++) {
    if (await checkBackendReady()) return true;
    await new Promise((r) => setTimeout(r, 600));
  }
  return false;
}

async function ensureBackendRunning() {
  if (await checkBackendReady()) {
    console.log("[PetCare] FastAPI backend da chay san tai", APP_URL);
    return;
  }

  console.log("[PetCare] Dang khoi dong FastAPI backend...");
  backendProc = spawn(
    PYTHON_BIN,
    ["-m", "uvicorn", "main:app", "--host", "127.0.0.1", "--port", "8010"],
    {
      cwd: BACKEND_DIR,
      stdio: "inherit",
    }
  );

  const ok = await waitForBackend();
  if (!ok) {
    console.error("[PetCare] Khong the ket noi FastAPI backend sau khi khoi dong.");
  }
}

function createWindow() {
  mainWindow = new BrowserWindow({
    width: 1380,
    height: 880,
    title: "PetCare Desktop - Oracle Database 23ai",
    webPreferences: {
      preload: path.join(__dirname, "preload.js"),
      contextIsolation: true,
      nodeIntegration: false,
    },
  });

  mainWindow.loadURL(APP_URL);
  mainWindow.on("closed", () => {
    mainWindow = null;
  });
}

app.whenReady().then(async () => {
  await ensureBackendRunning();
  createWindow();

  app.on("activate", () => {
    if (BrowserWindow.getAllWindows().length === 0) {
      createWindow();
    }
  });
});

app.on("window-all-closed", () => {
  if (backendProc) {
    backendProc.kill();
    backendProc = null;
  }
  if (process.platform !== "darwin") {
    app.quit();
  }
});
