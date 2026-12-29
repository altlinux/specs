%define appdir %_libdir/%name

Name: mattermost-desktop
Version: 6.4.3
Release: alt2

Summary: Mattermost desktop client
License: Apache-2.0
Group: Networking/Instant messaging
URL: https://mattermost.com/
VCS: https://github.com/mattermost/desktop

Source0: %name-%version.tar
Source1: node_modules.tar
Source2: %name.desktop

Patch0: system-electron-integration.patch
Patch1: disable-update-notifications.patch

ExcludeArch: %ix86

BuildRequires: node
BuildRequires: npm
BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: /proc

Requires: electron >= 42

%add_findreq_skiplist %appdir/node_modules/**/*
%add_findprov_skiplist %appdir/node_modules/**/*

%description
Mattermost Desktop is an Electron client for connecting to Mattermost servers.

%prep
%setup -a1
%autopatch -p1

# The source archive has no Git metadata
sed -i "s|^const VERSION = childProcess.execSync.*|const VERSION = '%version';|" webpack.config.base.js

%build
export npm_config_cache="$PWD/.npm-cache"
export npm_config_offline=true
export npm_config_audit=false
export npm_config_fund=false

# Apply upstream npm patches
./node_modules/.bin/patch-package
npm run build-prod
npm prune --omit=dev --ignore-scripts

# Replace the prebuilt Koffi addon with a build from source
node_arch=$(node -p process.arch)
rm -rf "node_modules/@koromix/koffi-linux-$node_arch"
find node_modules -type f -name '*.node' -delete
(cd node_modules/koffi && node cnoke.cjs -P . -D src/koffi)

# Keep the native addon and discard intermediate CMake files
find "node_modules/koffi/build/koffi/linux_$node_arch" -mindepth 1 -maxdepth 1 \
    -type d -exec rm -rf -- {} +

%install
install -d %buildroot%appdir %buildroot%_bindir
cp -a dist/. node_modules %buildroot%appdir/
rm -f %buildroot%appdir/assets/linux/create_desktop_file.sh
install -pm0644 package.json %buildroot%appdir/package.json
sed -i 's|"main": "dist/index.js"|"main": "index.js"|' %buildroot%appdir/package.json

cat > %buildroot%_bindir/%name <<'SCRIPT'
#!/bin/sh
export ELECTRON_IS_DEV=0
exec %_bindir/electron %appdir "$@"
SCRIPT
chmod 0755 %buildroot%_bindir/%name

install -Dpm0644 %SOURCE2 %buildroot%_desktopdir/%name.desktop
install -Dpm0644 src/assets/linux/app_icon.png \
    %buildroot%_iconsdir/hicolor/512x512/apps/%name.png

%files
%doc LICENSE.txt NOTICE.txt README.md
%_bindir/%name
%appdir/
%_desktopdir/%name.desktop
%_iconsdir/hicolor/512x512/apps/%name.png

%changelog
* Tue Dec 29 2026 Evgeniy Serov <scala@altlinux.org> 6.4.3-alt2
- Disabled update checks and hid the refresh banner.
- Switched to default node and npm.

* Mon Dec 21 2026 Evgeniy Serov <scala@altlinux.org> 6.4.3-alt1
- Updated to 6.4.3.

* Thu Dec 17 2026 Evgeniy Serov <scala@altlinux.org> 6.4.2-alt1
- Updated to 6.4.2.

* Tue Dec 08 2026 Evgeniy Serov <scala@altlinux.org> 6.4.1-alt1
- Updated to 6.4.1.

* Mon Dec 07 2026 Evgeniy Serov <scala@altlinux.org> 6.4.0-alt2
- Disable update checks.

* Tue Dec 01 2026 Evgeniy Serov <scala@altlinux.org> 6.4.0-alt1
- Initial build for Sisyphus.
