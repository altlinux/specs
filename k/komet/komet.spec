Name: komet
Version: 0.5.0
Release: alt0.1.dev24

Summary: Native client for the MAX messenger

License: GPL-3.0-only
Group: Networking/Instant messaging
# The distribution Flutter SDK has no i586 target.
ExcludeArch: %ix86
URL: https://github.com/KometTeam/Komet
# Source-url: https://github.com/KometTeam/Komet/tree/v0.5.0-dev.24
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: config.toml
Source3: build.sh
Source4: %name.desktop
Patch0: komet-no-calls.patch
Patch1: komet-system-native-libraries.patch

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust rpm-build-cmake gcc-c++ /proc
BuildRequires: flutter-tool flutter-desktop flutter-gtk
BuildRequires: /usr/bin/clang++ clang-devel /usr/bin/ninja /usr/bin/python3
BuildRequires: pkgconfig(gtk+-3.0) pkgconfig(libsecret-1) pkgconfig(jsoncpp)
BuildRequires: pkgconfig(mpv) pkgconfig(epoxy) pkgconfig(opus) pkgconfig(ogg)
BuildRequires: pkgconfig(libopusenc) pkgconfig(opusfile) pkgconfig(sdl2)
BuildRequires: libsqlite3-devel

# The private engine symlink makes debuginfo.req invent a bundle-local path.
# Flutter debug data is shipped under /usr/lib/debug/usr/lib, outside the
# standard lib64 path, so require its owning package instead. Keep all other
# automatically generated debug dependencies.
%filter_from_requires s|^/usr/lib/debug%_libdir/%name/lib/libflutter_linux_gtk\.so\.debug$|flutter-gtk-debuginfo|

%description
Komet is a free native client for the MAX messenger. It supports chats,
media and encrypted messages using an independently implemented protocol.
Calls are disabled in this build because the WebRTC plugin uses a prebuilt
library on Linux. Video playback uses the system libmpv.

%prep
%setup -a1
# Linux calls are disabled: flutter_webrtc downloads prebuilt libwebrtc.so.
# Only its Dart interface is retained; no native WebRTC plugin is registered.
%patch0 -p1
%patch1 -p1
install -Dm644 %SOURCE2 .cargo/config.toml
install -m644 locks/komet_tlottie.Cargo.lock native/komet_tlottie/rust/Cargo.lock

%build
export CARGO_HOME="$PWD/cargo-home"
export CARGO_NET_OFFLINE=true
export CARGO_TARGET_DIR="$PWD/rust-target"
%rust_build --locked --manifest-path pub-cache/hosted/pub.dev/kolibri-0.1.7/rust/Cargo.toml
%rust_build --locked --manifest-path native/komet_tlottie/rust/Cargo.toml
%rust_build --locked --manifest-path pub-cache/hosted/pub.dev/fjs-3.3.0/libfjs/Cargo.toml
bash %SOURCE3

%install
mkdir -p %buildroot%_libdir/%name
cp -a build/linux/*/release/bundle/. %buildroot%_libdir/%name/
# The shared engine comes from the distribution package.
rm -f %buildroot%_libdir/%name/lib/libflutter_linux_gtk.so
ln -s /usr/lib/libflutter_linux_gtk.so %buildroot%_libdir/%name/lib/libflutter_linux_gtk.so
rm -f %buildroot%_libdir/%name/data/icudtl.dat
# Keep ICU as a regular resource: apt does not index this data file.
install -m644 /usr/lib/flutter/icudtl.dat %buildroot%_libdir/%name/data/icudtl.dat
mkdir -p %buildroot%_bindir
ln -s %_libdir/%name/Komet %buildroot%_bindir/%name
install -Dm644 %SOURCE4 %buildroot%_desktopdir/%name.desktop
install -Dm644 assets/komet_icon.png %buildroot%_iconsdir/hicolor/1024x1024/apps/%name.png

%files
%_bindir/%name
%_libdir/%name/
%_desktopdir/%name.desktop
%_iconsdir/hicolor/1024x1024/apps/%name.png
%doc LICENSE README.md

%changelog
* Wed Dec 02 2026 Vitaly Lipatov <lav@altlinux.ru> 0.5.0-alt0.1.dev24
- initial build for Sisyphus.

