Name: freetube
Version: 0.26.0
Release: alt1

Summary: Private YouTube desktop client

License: AGPL-3.0-or-later
Group: Video
Url: https://freetubeapp.io/
ExcludeArch: %ix86

# Source-url: https://github.com/FreeTubeApp/FreeTube/archive/refs/tags/v0.26.0-beta.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar

Requires: electron
BuildRequires: /proc
BuildRequires: node
BuildRequires: pnpm

AutoReq: yes,nonodejs,nonodejs_native,nomono,nopython,nomingw32,nomingw64,noshebang

%description
FreeTube is an open source desktop YouTube player built with privacy in mind.
It provides a private interface for watching YouTube videos without ads or
Google tracking.

%prep
%setup -a1

%build
node_modules/.bin/webpack --mode=production --config-node-env=production \
  --config _scripts/webpack.main.config.js
node_modules/.bin/webpack --mode=production --config-node-env=production \
  --config _scripts/webpack.renderer.config.js
node_modules/.bin/webpack --mode=production --config-node-env=production \
  --config _scripts/webpack.preload.config.js
node_modules/.bin/webpack --config _scripts/webpack.botGuardScript.config.js
node _scripts/injectAllowedPaths.mjs

%install
install -d %buildroot%_libdir/freetube/dist
install -m644 package.json %buildroot%_libdir/freetube/package.json
cp -a dist/. %buildroot%_libdir/freetube/dist/
install -Dm644 _icons/icon.svg %buildroot%_datadir/pixmaps/freetube.svg

install -d %buildroot%_bindir
cat > %buildroot%_bindir/freetube <<'EOF'
#!/bin/sh
exec /usr/bin/electron %_libdir/freetube "$@"
EOF
chmod 755 %buildroot%_bindir/freetube

install -Dm644 /dev/stdin %buildroot%_datadir/applications/freetube.desktop <<'EOF'
[Desktop Entry]
Name=FreeTube
Comment=Private YouTube desktop client
Exec=freetube %%U
Terminal=false
Type=Application
Icon=freetube
Categories=AudioVideo;Video;Player;Network;
MimeType=x-scheme-handler/freetube;
EOF

%files
%_bindir/freetube
%_libdir/freetube/
%_datadir/applications/freetube.desktop
%_datadir/pixmaps/freetube.svg
%doc LICENSE

%changelog
* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 0.26.0-alt1
- initial build for Sisyphus
