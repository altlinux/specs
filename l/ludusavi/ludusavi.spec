Name:    ludusavi
Version: 0.32.2
Release: alt1

Summary: Backup tool for PC game saves
License: MIT
Group:   Games/Other
Url:     https://github.com/mtkennerly/ludusavi
VCS:     https://github.com/mtkennerly/ludusavi.git

Source: %name-%version.tar
Source1: %name-development-%version.tar

BuildRequires: rpm-build-rust
BuildRequires: glib2-devel libgio-devel libatk-devel libgtk+3-devel
BuildRequires: libappstream-devel appstream
BuildRequires: desktop-file-utils

Requires: libxkbcommon-x11

ExclusiveArch: x86_64

%description
Ludusavi is a tool for backing up your PC video game save data, written
in Rust. It is cross-platform and supports multiple game stores.

%prep
%setup -a1
%rust_prep

sed -i -e 's/"files":{[^}]*}/"files":{}/' \
    ./vendor/*/.cargo-checksum.json

sed -i -e 's/GameTool;//' -e '/^Encoding=UTF-8$/d' \
    assets/linux/com.mtkennerly.ludusavi.desktop

%build
CFLAGS+=" -ffat-lto-objects"
export RUSTUP_TOOLCHAIN=stable
export CARGO_TARGET_DIR=target

%rust_build

%check
appstreamcli validate --no-net "assets/linux/com.mtkennerly.ludusavi.metainfo.xml"
desktop-file-validate "assets/linux/com.mtkennerly.ludusavi.desktop"

%install
%rust_install

install -Dm644 assets/linux/com.mtkennerly.ludusavi.metainfo.xml -t %buildroot%_datadir/metainfo/
install -Dm644 assets/icon.png %buildroot%_iconsdir/hicolor/64x64/apps/com.mtkennerly.ludusavi.png
install -Dm644 assets/icon.svg %buildroot%_iconsdir/hicolor/scalable/apps/com.mtkennerly.ludusavi.svg
install -Dm644 assets/linux/com.mtkennerly.ludusavi.desktop -t %buildroot%_desktopdir/

install -dm755 %buildroot%_datadir/bash-completion/completions
%buildroot%_bindir/%name complete bash \
    > %buildroot%_datadir/bash-completion/completions/%name

install -dm755 %buildroot%_datadir/zsh/site-functions
%buildroot%_bindir/%name complete zsh \
    > %buildroot%_datadir/zsh/site-functions/_%name

install -dm755 %buildroot%_datadir/fish/vendor_completions.d
%buildroot%_bindir/%name complete fish \
    > %buildroot%_datadir/fish/vendor_completions.d/%name.fish

%files
%doc LICENSE README.md CHANGELOG.md
%_bindir/%name
%_datadir/bash-completion/completions/%name
%dir %_datadir/fish
%dir %_datadir/fish/vendor_completions.d
%_datadir/fish/vendor_completions.d/%name.fish
%_datadir/zsh/site-functions/_%name
%_datadir/metainfo/com.mtkennerly.ludusavi.metainfo.xml
%_desktopdir/com.mtkennerly.ludusavi.desktop
%_iconsdir/hicolor/64x64/apps/com.mtkennerly.ludusavi.png
%_iconsdir/hicolor/scalable/apps/com.mtkennerly.ludusavi.svg

%changelog
* Mon Dec 28 2026 Sergey Palcheh <minergenon@altlinux.org> 0.32.2-alt1
- new version 0.32.2

* Fri Dec 25 2026 Sergey Palcheh <minergenon@altlinux.org> 0.32.1-alt1
- new version 0.32.1

* Sun Jun 07 2026 Sergey Palcheh <minergenon@altlinux.org> 0.31.0-alt1
- new version 0.31.0

* Thu Mar 20 2025 Sergey Palcheh <minergenon@altlinux.org> 0.28.0-alt1
- Initial build for Sisyphus
