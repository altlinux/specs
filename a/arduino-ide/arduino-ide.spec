%define _unpackaged_files_terminate_build 1
%define electron_version 45.3.3
%define arduino_cli_version 1.5.1

Name: arduino-ide
Version: 2.3.10
Release: alt5

Summary: IDE for Arduino boards and compatible microcontroller platforms
License: AGPL-3.0
Group: Education
Url: https://arduino.cc
VCS: https://github.com/arduino/arduino-ide.git
ExclusiveArch: %electron_arches

Source0: %name-%version.tar
Source1: %name-%version-predownloaded.tar

Patch: %name-%version-%release.patch
Patch1: system-electron-skip-theia-ffmpeg.patch
Patch2: system-electron-drivelist-lazy-bindings.patch
Patch3: system-electron-disable-node-pty-native.patch
Patch4: system-native-node-modules.patch
Patch5: %name-%version-alt-theia-socket-credentials.patch

Requires: electron = %electron_version
Requires: arduino-cli
Requires: arduino-fwuploader
Requires: arduino-language-server
Requires: clangd
Requires: clang-tools
Requires: ripgrep
Requires: node-parcel-watcher
Requires: node-keytar
Requires: node-native-keymap

BuildRequires(pre): rpm-macros-electron
BuildRequires: /proc
BuildRequires: node
BuildRequires: yarn
BuildRequires: electron = %electron_version
BuildRequires: libsecret
BuildRequires: libxkbfile

%description
The Arduino Integrated Development Environment (IDE) is the official software
for programming Arduino microcontroller boards. Built on a Java-based
processing framework, it provides a streamlined, user-friendly interface for
both beginners and experienced developers.

%prep
%setup -a1
%autopatch -p1

%build
yarn --cwd arduino-ide-extension copy-i18n
yarn --cwd arduino-ide-extension build
yarn rebuild:browser

mkdir -p $TMPDIR/electron-dist
find %_libdir/electron -mindepth 1 -maxdepth 1 ! -name chrome-sandbox \
  -exec cp -a -t $TMPDIR/electron-dist {} +

THEIA_SYSTEM_ELECTRON=1 \
  THEIA_SYSTEM_PARCEL_WATCHER=1 \
  THEIA_SYSTEM_NATIVE_NODE_MODULES=1 \
  yarn --cwd electron-app build
ARDUINO_CLI_VERSION=%arduino_cli_version \
  ELECTRON_VERSION=%electron_version \
  ELECTRON_DIST=$TMPDIR/electron-dist \
  yarn --cwd electron-app package

%install
mkdir -p %buildroot%_libdir/arduino-ide/resources
mkdir -p %buildroot%_bindir

appdir=$(find electron-app/dist -mindepth 3 -maxdepth 3 -type d \
  -path '*/resources/app' -print -quit)
test -n "$appdir"
rm -f "$appdir"/plugins/cortex-debug/extension/options-doc.py
rm -f "$appdir"/plugins/cortex-debug/extension/serial-port-build.sh
rm -rf "$appdir"/plugins/cortex-debug/extension/binary_modules

mv "$appdir" %buildroot%_libdir/arduino-ide/resources/app

cat << EOF > %buildroot%_bindir/arduino-ide
#!/bin/bash
exec %_bindir/electron %_libdir/arduino-ide/resources/app "\$@"
EOF
chmod +x %buildroot%_bindir/arduino-ide

install -m644 -D arduino-ide.desktop %buildroot%_desktopdir/arduino-ide.desktop
install -m644 -D %buildroot%_libdir/arduino-ide/resources/app/resources/icons/512x512.png %buildroot%_iconsdir/arduino-ide.png

%files
%doc README.md LICENSE.txt
%_bindir/arduino-ide
%_libdir/arduino-ide
%_desktopdir/arduino-ide.desktop
%_iconsdir/arduino-ide.png

%changelog
* Thu Dec 10 2026 Grant Makyan <karonus@altlinux.org> 2.3.10-alt5
- Update electron version to 45.3.3.

* Fri Nov 13 2026 Grant Makyan <karonus@altlinux.org> 2.3.10-alt4
- Show sketch windows even without ready-to-show on Wayland (Closes: 61380).

* Mon Nov 02 2026 Grant Makyan <karonus@altlinux.org> 2.3.10-alt3
- Fix Russian interface translations. (Closes: 61050)

* Mon Sep 14 2026 Grant Makyan <karonus@altlinux.org> 2.3.10-alt2
- Use Russian as the default interface language.
- Fix About dialog metadata with system Electron.
- Update electron version to 42.10.1.

* Wed Aug 19 2026 Grant Makyan <karonus@altlinux.org> 2.3.10-alt1
- Update Arduino IDE to version 2.3.10.

* Wed Jul 08 2026 Grant Makyan <karonus@altlinux.org> 2.3.8-alt3
- Use system native Node.js modules.
- Exclude ix86 from build.
- Find packaged application resources by path.

* Sat Jun 27 2026 Grant Makyan <karonus@altlinux.org> 2.3.8-alt2
- Build with the system Electron package.
- Drop vendored Electron runtime and cached Electron headers.
- Use the system Arduino CLI package.

* Mon May 25 2026 Grant Makyan <karonus@altlinux.org> 2.3.8-alt1
- Add timeouts and allow degraded startup startup offline.
- Update Arduino IDE to version 2.3.8.

* Tue Feb 17 2026 Grant Makyan <karonus@altlinux.org> 2.3.7-alt2
- Revert 2.3.8 commit.

* Thu Jan 27 2026 Grant Makyan <karonus@altlinux.org> 2.3.7-alt1
- First build for ALT.
