%define appdir %_datadir/%name

Name:    drawio-desktop
Version: 33.0.9
Release: alt1

Summary: Desktop application for draw.io diagrams
License: GPL-3.0-only and Apache-2.0 and LGPL-2.1 and CC-BY-4.0
Group:   Graphics
URL:     https://github.com/jgraph/drawio-desktop
VCS:     https://github.com/jgraph/drawio-desktop

Source0: %name-%version.tar
Source1: node_modules.tar
Source2: drawio.tar
Source3: %name.desktop
Source4: test_modules.tar

Patch0: electron-42-clipboard.patch

BuildRequires: node

Requires: electron

ExcludeArch: %ix86

%description
The draw.io desktop application provides an Electron interface to the
draw.io diagram editor.

%prep
%setup -a1 -a2 -a4
%autopatch -p1

cp drawio/LICENSE drawio-LICENSE
cp drawio/README.md drawio-README.md

%install
install -d %buildroot%appdir/drawio/src/main
cp -a src package.json node_modules %buildroot%appdir/
cp -a drawio/src/main/webapp %buildroot%appdir/drawio/src/main/

# The desktop application does not use the Java server libraries
rm -rf %buildroot%appdir/drawio/src/main/webapp/WEB-INF

install -d %buildroot%_bindir
cat > %buildroot%_bindir/%name <<'EOF'
#!/bin/sh
export DRAWIO_DISABLE_UPDATE=true
exec %_bindir/electron %appdir "$@"
EOF
chmod 0755 %buildroot%_bindir/%name
install -Dpm0644 %SOURCE3 %buildroot%_desktopdir/%name.desktop
install -Dpm0644 build/256x256.png \
    %buildroot%_iconsdir/hicolor/256x256/apps/%name.png

%check
NODE_PATH="$PWD/test_modules:$PWD/node_modules" node --test src/test/*.test.js

%files
%doc LICENSE README.md drawio-LICENSE drawio-README.md
%_bindir/%name
%appdir/
%_desktopdir/%name.desktop
%_iconsdir/hicolor/256x256/apps/%name.png

%changelog
* Mon Dec 28 2026 Evgeniy Serov <scala@altlinux.org> 33.0.9-alt1
- Updated to 33.0.9.

* Tue Dec 22 2026 Evgeniy Serov <scala@altlinux.org> 33.0.6-alt1
- Updated to 33.0.6.

* Tue Dec 08 2026 Evgeniy Serov <scala@altlinux.org> 32.8.0-alt1
- Initial build for Sisyphus.
