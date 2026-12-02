%define upstream_version 1.0.4-20

Name: webmax-linux
Version: 1.0.4.20
Release: alt1

Summary: Unofficial MAX messenger web client

License: MIT
Group: Networking/Instant messaging
URL: https://github.com/WildCatKnA/webmax-linux
# Source-url: https://github.com/WildCatKnA/webmax-linux/archive/refs/tags/v%upstream_version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: webmax.desktop

# System Electron is unavailable on 32-bit x86.
ExcludeArch: %ix86
BuildRequires: npm /proc node-asar desktop-file-utils

%description
WebMax is an unofficial desktop client for the MAX messenger. It loads
web.max.ru and adds a system tray icon, notifications and desktop integration.

%prep
%setup -a1

%build
node_modules/.bin/tsc
cp src/mainapp.html src/picker.html src/picker.js src/viewer.html dist/
mkdir app
cp -a dist assets package.json app/
cp -a node_modules app/
# Keep only production dependencies in the application archive, offline.
cd app
node <<'JS'
const fs = require('fs');
const pkg = JSON.parse(fs.readFileSync('package.json', 'utf8'));
delete pkg.devDependencies;
delete pkg.scripts;
delete pkg.build;
fs.writeFileSync('package.json', JSON.stringify(pkg, null, 2) + '\n');
JS
npm prune --omit=dev --omit=optional --ignore-scripts --offline
cd ..
asar pack app webmax.asar

%check
desktop-file-validate %SOURCE2
# Check that the archive has its entry point and renderer resources.
asar list webmax.asar | grep -Fx /dist/index.js
asar list webmax.asar | grep -Fx /dist/preload.js
asar list webmax.asar | grep -Fx /dist/picker.html
asar list webmax.asar | grep -Fx /node_modules/electron-store/index.js

%install
install -Dm644 webmax.asar %buildroot%_datadir/webmax/webmax.asar
install -Dm644 %SOURCE2 %buildroot%_desktopdir/webmax.desktop
install -Dm644 assets/app.svg %buildroot%_iconsdir/hicolor/scalable/apps/webmax.svg
install -Dm644 icon.png %buildroot%_iconsdir/hicolor/256x256/apps/webmax.png
install -d %buildroot%_bindir
cat > %buildroot%_bindir/webmax <<'LAUNCHER'
#!/bin/sh
exec /usr/bin/electron %_datadir/webmax/webmax.asar "$@"
LAUNCHER
chmod 755 %buildroot%_bindir/webmax

%files
%doc LICENSE README.md
%_bindir/webmax
%_datadir/webmax/
%_desktopdir/webmax.desktop
%_iconsdir/hicolor/*/apps/webmax.*

%changelog
* Wed Dec 02 2026 Vitaly Lipatov <lav@altlinux.ru> 1.0.4.20-alt1
- initial build for Sisyphus (no ix86: system Electron unavailable).

