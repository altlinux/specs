Name: mostik
Version: 0.12.5
Release: alt1

Summary: Unofficial desktop client for Yandex Telemost

License: MIT and BSD-3-Clause
Group: Networking/Instant messaging
URL: https://github.com/mostik-dev/Mostik
# Source-url: https://github.com/mostik-dev/Mostik.git
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: config.toml

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust /proc
BuildRequires: rust-wasm32-unknown-unknown-target
ExcludeArch: %ix86
BuildRequires: /usr/bin/wasm-bindgen
BuildRequires: libwebkit2gtk4.1-devel libsoup3.0-devel
BuildRequires: libayatana-appindicator3-devel
BuildRequires: libgtk+3-devel libcairo-devel libpango-devel libgdk-pixbuf-devel
BuildRequires: libalsa-devel libdbus-devel
Requires: libayatana-appindicator3-1

%description
Mostik is an unofficial desktop client for Yandex Telemost chats and
meetings. It is built with Rust, Tauri and Leptos.

%prep
%setup -a1
install -vD %SOURCE2 .cargo/config.toml

%build
./scripts/ui.sh build --release
cargo build --release --manifest-path app/src-tauri/Cargo.toml \
    --bin mostik --features tauri/custom-protocol --offline

%install
install -Dm755 target/release/mostik %buildroot%_bindir/mostik
install -Dm644 app/src-tauri/icons/32x32.png \
    %buildroot%_iconsdir/hicolor/32x32/apps/mostik.png
install -Dm644 app/src-tauri/icons/128x128.png \
    %buildroot%_iconsdir/hicolor/128x128/apps/mostik.png
install -Dm644 app/src-tauri/icons/128x128@2x.png \
    %buildroot%_iconsdir/hicolor/256x256/apps/mostik.png
install -Dm644 app/src-tauri/icons/icon.png \
    %buildroot%_iconsdir/hicolor/512x512/apps/mostik.png
install -Dm644 app/src-tauri/tauri.conf.json %buildroot%_datadir/mostik/tauri.conf.json
install -Dm644 LICENSE %buildroot%_datadir/licenses/mostik/LICENSE
install -d %buildroot%_desktopdir
cat > %buildroot%_desktopdir/mostik.desktop <<'EOF_DESKTOP'
[Desktop Entry]
Type=Application
Name=Mostik
Comment=Unofficial Yandex Telemost client
Exec=mostik
Icon=mostik
Categories=Network;InstantMessaging;
EOF_DESKTOP

%files
%_bindir/mostik
%_desktopdir/mostik.desktop
%_iconsdir/hicolor/*/apps/mostik.png
%_datadir/mostik/tauri.conf.json
%_datadir/licenses/mostik/LICENSE

%changelog
* Thu Dec 31 2026 Vitaly Lipatov <lav@altlinux.ru> 0.12.5-alt1
- new version 0.12.5

* Thu Dec 24 2026 Vitaly Lipatov <lav@altlinux.ru> 0.11.0-alt1
- new version (0.11.0) with rpmrb script
- build with system wasm-bindgen 0.2.128.
- add BSD-3-Clause to License (bundled spelling dictionaries).

* Thu Dec 17 2026 Vitaly Lipatov <lav@altlinux.ru> 0.9.0-alt1
- initial build for Sisyphus.
- ExcludeArch: %%ix86 (rust-wasm32-unknown-unknown-target is unavailable).
