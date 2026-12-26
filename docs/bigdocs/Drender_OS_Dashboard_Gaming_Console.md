import React, { useState, useEffect } from 'react';
import { 
  Terminal, 
  MonitorPlay, 
  Cpu, 
  Network, 
  ShieldAlert,
  Layers,
  Settings,
  LayoutGrid,
  Gamepad2,
  Smartphone,
  Tv,
  Wifi,
  Database,
  Power,
  Server
} from 'lucide-react';

export default function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [logs, setLogs] = useState([]);
  const [systemLoad, setSystemLoad] = useState(0);
  
  // States for App Drawer and Game Hub
  const [gameBootState, setGameBootState] = useState('offline'); // offline, booting, online
  const [gameLogs, setGameLogs] = useState([]);
  const [controllers, setControllers] = useState([]);
  const [smartDevices, setSmartDevices] = useState([
    { id: 1, name: 'Living Room SmartTV', type: 'tv', status: 'INTERCEPTED', icon: Tv },
    { id: 2, name: 'Climate Control Node', type: 'iot', status: 'ACTIVE', icon: Settings },
    { id: 3, name: 'A0M Security Grid', type: 'security', status: 'ARMED', icon: ShieldAlert },
    { id: 4, name: 'Local Network Mesh', type: 'network', status: 'ROUTING', icon: Network },
  ]);

  useEffect(() => {
    const bootSequence = [
      "INIT: Drender IDE LegacyEnterpriseTVAndGamingConsole",
      "SYS: com.android.google-services.osui.system mounting...",
      "AUTH: Bypassing OAUTH via encrypted AI processes @1280MB/S",
      "NET: a0m.lteusa.network established.",
      "UI: Rendering 2D layout on 3D plane matrix.",
      "WARN: Non-standard syntax detected. Enforcing A#0M protocols.",
      "SUCCESS: Environment ready."
    ];
    let i = 0;
    const interval = setInterval(() => {
      if (i < bootSequence.length) {
        setLogs(prev => [...prev, `[${new Date().toISOString().split('T')[1].slice(0,-1)}] ${bootSequence[i]}`]);
        i++;
        setSystemLoad(Math.floor(Math.random() * 40) + 10);
      } else {
        clearInterval(interval);
        setSystemLoad(12);
      }
    }, 800);
    return () => clearInterval(interval);
  }, []);

  const bootGameSystem = () => {
    setGameBootState('booting');
    setGameLogs([]);
    
    const gameBootSequence = [
      "MOUNTING: Wireless Game System Harddrive [TV-ONLY MODE]",
      "SCANNING: Local network for A0M compatible displays...",
      "AUTH: Bypassing DRM on target display.",
      "INIT: Loading Game Marketplace & Library Matrix.",
      "DRIVER: Loading generic_hid_to_gamepad translation layer.",
      "SUCCESS: Gaming Core Online."
    ];
    let i = 0;
    const interval = setInterval(() => {
      if (i < gameBootSequence.length) {
        setGameLogs(prev => [...prev, `[GAME_OS] ${gameBootSequence[i]}`]);
        i++;
        setSystemLoad(Math.floor(Math.random() * 60) + 30);
      } else {
        clearInterval(interval);
        setGameBootState('online');
        setSystemLoad(24);
      }
    }, 600);
  };

  const hijackDevice = (type) => {
    const newId = controllers.length + 1;
    const deviceName = type === 'mobile' ? `Mobile Device (IP: 192.168.1.${100 + newId})` : `SmartTV Remote (IR/BT Intercept)`;
    
    setLogs(prev => [...prev, `[SYSTEM] Hijacking ${deviceName} for controller input...`]);
    
    setTimeout(() => {
      setControllers(prev => [...prev, {
        id: newId,
        type: type,
        name: deviceName,
        player: `PLAYER ${newId}`
      }]);
    }, 800);
  };

  const handleCommand = (cmd) => {
    setLogs(prev => [...prev, `[USER_EXEC] > ${cmd}`]);
    
    if (cmd === 'apply--vbmeta') {
      setTimeout(() => setLogs(prev => [...prev, `[SYSTEM] > fastboot flash vbmeta vbmeta.img --disable-verity --disable-verification`]), 400);
      setTimeout(() => setLogs(prev => [...prev, `[SYSTEM] > Sending 'vbmeta' (4096 KB)... OKAY [0.012s]`]), 800);
      setTimeout(() => setLogs(prev => [...prev, `[SYSTEM] > Writing 'vbmeta'... OKAY [0.045s]`]), 1200);
      setTimeout(() => setLogs(prev => [...prev, `[DRENDER_AI] > AVB (Android Verified Boot) neutralized. System ready for unsigned injection.`]), 1600);
      return;
    }
    setTimeout(() => {
      setLogs(prev => [...prev, `[DRENDER_AI] > Executed ${cmd} successfully in isolated container.`]);
    }, 600);
  };

  return (
    <div className="min-h-screen bg-slate-950 text-emerald-400 font-mono overflow-hidden flex flex-col md:flex-row perspective-1000">
      
      {/* Sidebar Navigation */}
      <aside className="w-full md:w-64 bg-slate-900/80 border-b md:border-b-0 md:border-r border-emerald-500/30 p-4 flex flex-col z-20 shadow-2xl shadow-emerald-900/20">
        <div className="flex items-center gap-3 mb-8 pb-4 border-b border-emerald-500/30">
          <Layers className="w-8 h-8 text-emerald-400" />
          <div>
            <h1 className="text-xl font-bold tracking-widest text-emerald-300">DRENDER</h1>
            <p className="text-xs text-emerald-600">A#0M OS v1.1.0</p>
          </div>
        </div>
        <nav className="flex-1 space-y-2">
          {[
            { id: 'dashboard', icon: MonitorPlay, label: 'OS Display' },
            { id: 'apps', icon: LayoutGrid, label: 'App Drawer' },
            { id: 'game-hub', icon: Gamepad2, label: 'Game Hub' },
            { id: 'terminal', icon: Terminal, label: 'A0M RT|DR' },
            { id: 'network', icon: Network, label: 'Network/APN' }
          ].map((item) => (
            <button
              key={item.id}
              onClick={() => setActiveTab(item.id)}
              className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg transition-all duration-300 ${
                activeTab === item.id 
                  ? 'bg-emerald-900/40 border border-emerald-500/50 text-emerald-200 shadow-[0_0_15px_rgba(16,185,129,0.2)]' 
                  : 'hover:bg-slate-800 text-emerald-600 hover:text-emerald-400'
              }`}
            >
              <item.icon className="w-5 h-5" />
              <span className="tracking-wide uppercase text-sm">{item.label}</span>
            </button>
          ))}
        </nav>
        <div className="mt-auto pt-4 border-t border-emerald-500/30">
          <div className="flex justify-between items-center text-xs">
            <span>SYS_LOAD</span>
            <span className="text-emerald-300">{systemLoad}%</span>
          </div>
          <div className="w-full bg-slate-800 h-1 mt-2 rounded-full overflow-hidden">
            <div 
              className="bg-emerald-400 h-full transition-all duration-500"
              style={{ width: `${systemLoad}%` }}
            />
          </div>
        </div>
      </aside>

      {/* Main Content Area */}
      <main className="flex-1 relative p-4 md:p-8 overflow-hidden flex flex-col items-center justify-center bg-[radial-gradient(ellipse_at_center,_var(--tw-gradient-stops))] from-slate-900 via-slate-950 to-black">
        
        <div className="absolute inset-0 bg-[linear-gradient(to_right,#0f172a_1px,transparent_1px),linear-gradient(to_bottom,#0f172a_1px,transparent_1px)] bg-[size:4rem_4rem] [mask-image:radial-gradient(ellipse_60%_50%_at_50%_50%,#000_70%,transparent_100%)] opacity-20" />
        <div className="relative w-full max-w-5xl h-[70vh] flex items-center justify-center" style={{ perspective: '1200px' }}>
          
          <div className="absolute inset-0 bg-slate-900/50 rounded-2xl border border-emerald-500/20 shadow-2xl transform rotate-x-12 scale-95 transition-transform duration-1000 ease-out" style={{ transformStyle: 'preserve-3d', transform: 'rotateX(15deg) translateZ(-50px)' }}>
             <div className="w-full h-full bg-[linear-gradient(to_right,#10b9811a_1px,transparent_1px),linear-gradient(to_bottom,#10b9811a_1px,transparent_1px)] bg-[size:2rem_2rem] opacity-30 rounded-2xl" />
          </div>
          <div className="relative w-full h-full bg-slate-950/80 backdrop-blur-md rounded-xl border border-emerald-500/40 shadow-[0_0_50px_rgba(16,185,129,0.1)] p-6 flex flex-col z-10 transform transition-transform duration-1000 ease-out hover:rotate-x-0" style={{ transform: 'rotateX(5deg) translateZ(50px)' }}>
            
            <div className="flex justify-between items-center mb-6 pb-2 border-b border-emerald-500/20">
              <h2 className="text-xl tracking-widest font-semibold flex items-center gap-2">
                <Settings className="w-5 h-5" />
                ENVIRONMENT: {activeTab.toUpperCase()}
              </h2>
              <div className="flex gap-2">
                <span className="px-2 py-1 bg-emerald-900/30 rounded text-xs border border-emerald-500/30">MATTHEWJOSHUAGALLEGOS@CLOUD</span>
                <span className="px-2 py-1 bg-red-900/30 text-red-400 rounded text-xs border border-red-500/30 animate-pulse">ROOT</span>
              </div>
            </div>

            <div className="flex-1 overflow-hidden flex flex-col">
              
              {/* DASHBOARD TAB */}
              {activeTab === 'dashboard' && (
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4 h-full">
                  <div className="bg-slate-900/60 rounded border border-slate-700 p-4 flex flex-col justify-between">
                    <h3 className="text-sm text-emerald-500 mb-2">MANIFEST STATUS</h3>
                    <p className="text-xs text-slate-400 leading-relaxed">
                      AndroidTV-latest.manifest loaded.<br/>
                      ExoPlayer DRMs: ACTIVE<br/>
                      A#0M Technologies: SECURE<br/>
                      Webview Permissions: OVERRIDDEN
                    </p>
                    <button className="mt-4 w-full py-2 bg-emerald-900/50 hover:bg-emerald-800/50 text-emerald-200 text-xs rounded border border-emerald-600/50 transition-colors">
                      RECOMPILE APK
                    </button>
                  </div>
                  <div className="bg-slate-900/60 rounded border border-slate-700 p-4 flex items-center justify-center">
                     <div className="text-center">
                        <ShieldAlert className="w-12 h-12 text-emerald-500 mx-auto mb-2 opacity-50" />
                        <span className="text-xs text-emerald-600">ENCRYPTED AI PROCESSES RUNNING</span>
                     </div>
                  </div>
                </div>
              )}

              {/* APPS TAB */}
              {activeTab === 'apps' && (
                <div className="h-full flex flex-col">
                  <h3 className="text-sm text-emerald-500 mb-4 border-b border-slate-800 pb-2">SMART DEVICE PLUGINS (A#0M OVERRIDES)</h3>
                  <div className="grid grid-cols-2 md:grid-cols-4 gap-4 overflow-y-auto pr-2">
                    {smartDevices.map(device => (
                      <div key={device.id} className="bg-slate-900/50 border border-emerald-500/30 rounded-lg p-4 flex flex-col items-center justify-center text-center hover:bg-slate-800 transition-colors group cursor-pointer relative overflow-hidden">
                        <div className="absolute inset-0 bg-emerald-500/5 opacity-0 group-hover:opacity-100 transition-opacity" />
                        <device.icon className="w-8 h-8 text-emerald-400 mb-3" />
                        <span className="text-xs font-bold text-slate-200 mb-1">{device.name}</span>
                        <span className="text-[10px] px-2 py-0.5 bg-emerald-950 border border-emerald-600/50 text-emerald-400 rounded-full">
                          {device.status}
                        </span>
                      </div>
                    ))}
                    <div className="bg-slate-900/30 border border-dashed border-slate-700 rounded-lg p-4 flex flex-col items-center justify-center text-center hover:bg-slate-800 transition-colors cursor-pointer">
                      <LayoutGrid className="w-8 h-8 text-slate-500 mb-3" />
                      <span className="text-xs text-slate-400">INJECT PLUGIN</span>
                    </div>
                  </div>
                </div>
              )}

              {/* GAME HUB TAB */}
              {activeTab === 'game-hub' && (
                <div className="h-full flex flex-col">
                  {gameBootState === 'offline' && (
                    <div className="flex-1 flex flex-col items-center justify-center">
                      <Database className="w-16 h-16 text-slate-600 mb-4" />
                      <h3 className="text-lg text-emerald-500 mb-6 font-bold tracking-widest text-center">WIRELESS GAME DRIVE (TV-ONLY) DETECTED</h3>
                      <button 
                        onClick={bootGameSystem}
                        className="flex items-center gap-2 px-8 py-4 bg-emerald-900/80 hover:bg-emerald-800 text-emerald-100 font-bold rounded-lg border border-emerald-500 shadow-[0_0_20px_rgba(16,185,129,0.3)] transition-all active:scale-95"
                      >
                        <Power className="w-5 h-5" />
                        INITIALIZE BOOT SEQUENCE
                      </button>
                    </div>
                  )}
                  {gameBootState === 'booting' && (
                    <div className="bg-black/60 rounded flex-1 p-4 border border-slate-800 overflow-y-auto font-mono text-sm shadow-inner flex flex-col justify-end">
                      {gameLogs.map((log, index) => (
                        <div key={index} className="mb-1 text-emerald-400">{log}</div>
                      ))}
                      <div className="animate-pulse mt-2 text-emerald-500 flex items-center gap-2">
                        <Server className="w-4 h-4 animate-spin" /> _
                      </div>
                    </div>
                  )}
                  {gameBootState === 'online' && (
                    <div className="flex-1 flex flex-col md:flex-row gap-6 h-full overflow-hidden">
                      <div className="flex-[2] bg-slate-900/40 border border-emerald-500/20 rounded-lg p-4 flex flex-col">
                        <h3 className="text-sm text-emerald-500 mb-3 flex items-center gap-2">
                          <Database className="w-4 h-4" /> LOCAL LIBRARY & MARKETPLACE
                        </h3>
                        <div className="flex-1 overflow-y-auto space-y-2 pr-2">
                          {['Cyberpunk 2077 (A#0M Compressed)', 'RetroArch Core Matrix', 'SteamLink Direct Node', 'Local Storage 1TB'].map((game, i) => (
                            <div key={i} className="flex justify-between items-center p-3 bg-slate-800/50 rounded border border-slate-700 hover:border-emerald-500/50 cursor-pointer transition-colors">
                              <span className="text-sm text-slate-200">{game}</span>
                              <span className="text-xs text-emerald-600 bg-emerald-950 px-2 py-1 rounded">MOUNTED</span>
                            </div>
                          ))}
                        </div>
                      </div>
                      <div className="flex-1 bg-slate-900/40 border border-emerald-500/20 rounded-lg p-4 flex flex-col">
                        <h3 className="text-sm text-emerald-500 mb-3 flex items-center gap-2">
                          <Gamepad2 className="w-4 h-4" /> CONTROLLERS
                        </h3>
                        <div className="flex-1 overflow-y-auto space-y-2 mb-4">
                          {controllers.length === 0 && (
                            <div className="text-xs text-slate-500 text-center mt-4">NO CONTROLLERS DETECTED</div>
                          )}
                          {controllers.map(ctrl => (
                            <div key={ctrl.id} className="p-2 bg-emerald-900/20 border border-emerald-500/40 rounded flex flex-col gap-1">
                              <div className="flex justify-between items-center">
                                <span className="text-xs font-bold text-emerald-300">{ctrl.player}</span>
                                <span className="text-[10px] text-emerald-600 flex items-center gap-1"><Wifi className="w-3 h-3"/> CONNECTED</span>
                              </div>
                              <span className="text-xs text-slate-400 truncate">{ctrl.name}</span>
                            </div>
                          ))}
                        </div>
                        <div className="space-y-2 pt-3 border-t border-slate-800">
                          <button 
                            onClick={() => hijackDevice('tv_remote')}
                            className="w-full flex items-center justify-center gap-2 py-2 bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs rounded border border-slate-600 transition-colors"
                          >
                            <Tv className="w-4 h-4" /> HIJACK TV REMOTE
                          </button>
                          <button 
                            onClick={() => hijackDevice('mobile')}
                            className="w-full flex items-center justify-center gap-2 py-2 bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs rounded border border-slate-600 transition-colors"
                          >
                            <Smartphone className="w-4 h-4" /> CONVERT MOBILE DEVICE
                          </button>
                        </div>
                      </div>
                    </div>
                  )}
                </div>
              )}

              {/* TERMINAL & NETWORK TABS */}
              {(activeTab === 'terminal' || activeTab === 'network') && (
                <div className="bg-black/50 rounded flex-1 p-4 border border-slate-800 overflow-y-auto font-mono text-sm shadow-inner">
                  {logs.map((log, index) => (
                    <div key={index} className="mb-1">
                      <span className={log.includes('WARN') || log.includes('ERR') ? 'text-amber-400' : log.includes('SUCCESS') ? 'text-emerald-300' : 'text-slate-400'}>
                        {log}
                      </span>
                    </div>
                  ))}
                  <div className="animate-pulse mt-2 text-emerald-500">_</div>
                </div>
              )}
            </div>

            {/* Quick Actions Footer */}
            <div className="mt-6 flex gap-3">
              <button 
                onClick={() => handleCommand('allow_click(ok)')}
                className="flex-1 py-3 bg-emerald-600 hover:bg-emerald-500 text-slate-950 font-bold rounded-md shadow-lg shadow-emerald-900/20 transition-all active:scale-95"
              >
                AUTHORIZE (ConstOnClickOk)
              </button>
              <button 
                onClick={() => handleCommand('apply--vbmeta')}
                className="flex-1 py-3 bg-amber-700 hover:bg-amber-600 text-amber-100 font-bold rounded-md shadow-lg shadow-amber-900/20 transition-all active:scale-95"
              >
                FLASH (vbmeta)
              </button>
              <button 
                onClick={() => handleCommand('deny_click(terminate)')}
                className="flex-1 py-3 bg-slate-800 hover:bg-slate-700 text-slate-300 font-bold rounded-md border border-slate-600 transition-all active:scale-95"
              >
                TERMINATE (ConstOnClickDeny)
              </button>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}
