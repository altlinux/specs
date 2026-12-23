%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%def_with check

Name: luciole
Version: 1.3.0
Release: alt1

Summary: A smooth, native Wayland file manager
License: MIT
Group: Graphical desktop/Other
Url: https://github.com/noctalia-dev/luciole

Source: %name-%version.tar

ExcludeArch: %ix86

BuildRequires(pre): rpm-macros-meson

BuildRequires: meson
BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: pkgconfig(wayland-protocols)
BuildRequires: pkgconfig(wayland-scanner)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(libcurl)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(gdk-pixbuf-2.0)
BuildRequires: pkgconfig(stb)
BuildRequires: pkgconfig(tomlplusplus)
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(egl)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-egl)
BuildRequires: pkgconfig(freetype2)
BuildRequires: pkgconfig(pango)
BuildRequires: pkgconfig(nlohmann_json)
BuildRequires: pkgconfig(libarchive)
BuildRequires: pkgconfig(liblzma)
BuildRequires: pkgconfig(libacl)
BuildRequires: pkgconfig(librsvg-2.0)
BuildRequires: pkgconfig(wayland-cursor)
BuildRequires: /usr/bin/dbus-daemon
BuildRequires: pkgconfig(libwebp)
BuildRequires: pkgconfig(wayland-server)
BuildRequires: /proc

%if_with check
BuildRequires: ffmpeg
BuildRequires: ffprobe
BuildRequires: ffmpegthumbnailer
BuildRequires: poppler
BuildRequires: 7-zip
%endif

Requires: shared-mime-info
Requires: icon-theme-adwaita
Requires: gsettings-desktop-schemas
Requires: glycin-2-loaders
Requires: gvfs-backends
Requires: glib-networking
Requires: ffmpeg
Requires: ffprobe
Requires: ffmpegthumbnailer
Requires: poppler
Requires: bat
Requires: 7-zip
Requires: xdg-terminal-exec
Requires: xdg-desktop-portal

%description
A native Wayland file manager built to stay smooth: quick to start,
fluid when scrolling through large folders, and previews that never
block the window.

It offers grid, list and Miller column views, tabs, split view and
rich file previews, and runs on any Wayland compositor. It also serves
as the Open and Save file picker for other applications through
xdg-desktop-portal. It pairs naturally with Noctalia and Umbriel.
Under the hood: C++23, direct Wayland and OpenGL ES, with no Qt or GTK.

%prep
%setup
sed -i "s|assets/icons/|%_iconsdir/hicolor/scalable/apps/|" README.md
sed -i "s|assets/screenshots/||g" README.md

%build
%meson \
       -Dbuild_revision=%version \
       -Dbuildtype=release \
       -Dnative_optimizations=false \
       -Dbenchmarks=false \
%if_with check
       -Dtests=enabled
%else
       -Dtests=disabled
%endif
%meson_build

%install
%meson_install

%check
%__meson test \
         --num-processes 1 \
         --print-errorlogs -C %__builddir \
         --exclude "luciole:archive-service" \
         --exclude "luciole:thumbnail" \
         --exclude "luciole:create-service" \
         --exclude "luciole:create-service-without-rename-flags" \
         --exclude "luciole:rename-service" \
         --exclude "luciole:rename-service-without-rename-flags" \
         --exclude "luciole:transfer-service" \
         --exclude "luciole:transfer-service-without-rename-flags" \
         --exclude "luciole:trash-service"

%files
%doc LICENSE README.md assets/screenshots/*.png docs
%_bindir/luciole
%_desktopdir/dev.noctalia.luciole-chooser.desktop
%_desktopdir/dev.noctalia.luciole.desktop
%_datadir/dbus-1/services/dev.noctalia.luciole.FileManager1.service
%_datadir/dbus-1/services/org.freedesktop.impl.portal.desktop.luciole.service
%_iconsdir/hicolor/scalable/apps/dev.noctalia.luciole.svg
%_datadir/licenses/luciole/LICENSE
%dir %_datadir/luciole
%dir %_datadir/luciole/assets
%dir %_datadir/luciole/assets/fonts
%_datadir/luciole/assets/fonts/noctalia-tabler.ttf
%_datadir/luciole/assets/fonts/tabler-icons-license.txt
%_datadir/luciole/assets/fonts/tabler.json
%dir %_datadir/luciole/assets/translations
%_datadir/luciole/assets/translations/ar.json
%_datadir/luciole/assets/translations/cs.json
%_datadir/luciole/assets/translations/de.json
%_datadir/luciole/assets/translations/en.json
%_datadir/luciole/assets/translations/es.json
%_datadir/luciole/assets/translations/fr.json
%_datadir/luciole/assets/translations/it.json
%_datadir/luciole/assets/translations/ja.json
%_datadir/luciole/assets/translations/ko.json
%_datadir/luciole/assets/translations/nl.json
%_datadir/luciole/assets/translations/pl.json
%_datadir/luciole/assets/translations/pt-BR.json
%_datadir/luciole/assets/translations/ro.json
%_datadir/luciole/assets/translations/ru.json
%_datadir/luciole/assets/translations/sv.json
%_datadir/luciole/assets/translations/th.json
%_datadir/luciole/assets/translations/uk-UA.json
%_datadir/luciole/assets/translations/zh-Hans.json
%_datadir/xdg-desktop-portal/portals/luciole.portal
%_datadir/bash-completion/completions/luciole
%_datadir/fish/vendor_completions.d/luciole.fish
%_datadir/zsh/site-functions/_luciole

%changelog
* Wed Dec 23 2026 Nikolay Strelkov <snk@altlinux.org> 1.3.0-alt1
- New version 1.3.0.

* Wed Dec 16 2026 Nikolay Strelkov <snk@altlinux.org> 1.2.0-alt1
- New version 1.2.0.

* Sat Dec 12 2026 Nikolay Strelkov <snk@altlinux.org> 1.1.0-alt1
- Initial build for Sisyphus
