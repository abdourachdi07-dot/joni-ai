import { app, BrowserWindow } from "electron";

app.whenReady().then(() => {

  const win = new BrowserWindow({
    width: 1200,
    height: 800
  });

  // اختبار مباشر بدون React ولا Vite
  win.loadURL("data:text/html,<h1 style='color:white;background:black;height:100vh;display:flex;align-items:center;justify-content:center;'>ELECTRON WORKS</h1>");

});