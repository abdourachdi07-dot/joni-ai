const { app, BrowserWindow } = require("electron");

function createWindow() {
  const win = new BrowserWindow({
    width: 1300,
    height: 800,
    backgroundColor: "#0a0a0a"
  });

  win.loadURL("http://localhost:5173");
}

app.whenReady().then(createWindow);