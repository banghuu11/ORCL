const { contextBridge } = require("electron");

contextBridge.exposeInMainWorld("petcareDesktop", {
  platform: process.platform,
  electronVersion: process.versions.electron,
});
