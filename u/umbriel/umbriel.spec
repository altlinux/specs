%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%def_with check

Name: umbriel
Version: 1.1.0
Release: alt1

Summary: A Wayland compositor designed for daily use
License: MIT
Group: Graphical desktop/Other
Url: https://github.com/noctalia-dev/umbriel

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson

BuildRequires: meson
BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: pkgconfig(wayland-server)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-protocols)
BuildRequires: pkgconfig(wlroots-0.20)
BuildRequires: pkgconfig(jemalloc)
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(libinput)
BuildRequires: pkgconfig(libeis-1.0)
BuildRequires: pkgconfig(tomlplusplus)
BuildRequires: pkgconfig(nlohmann_json)
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(pangocairo)
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(libdisplay-info)
BuildRequires: pkgconfig(lcms2)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(xcb-icccm)
BuildRequires: pkgconfig(egl)
BuildRequires: pkgconfig(gbm)
BuildRequires: /proc

%if_with check
BuildRequires: xkeyboard-config
%endif

Requires: fonts-ttf-adwaita
Requires: xdg-desktop-portal-umbriel
Requires: kitty

%description
A Wayland compositor designed for daily use, with scrolling, dwindle,
master, and stacking layouts, per-output workspaces, window rules, blur,
shadows, and fluid animations.

It runs independently and pairs with Noctalia, which provides a first-class
desktop shell on top. Under the hood: C++23, wlroots, and umbrielfx, an
in-tree hard fork of SceneFX.

%prep
%setup

%build
%meson \
       -Dbuildtype=release \
       -Dharness=disabled \
%if_with check
       -Dtests=enabled
%else
       -Dtests=disabled
%endif
%meson_build

%install
%meson_install

install -d %buildroot%_datadir/bash-completion/completions/ %buildroot%_datadir/fish/vendor_completions.d/ %buildroot%_datadir/zsh/site-functions/

%buildroot%_bindir/umbriel completions bash > %buildroot%_datadir/bash-completion/completions/umbriel
%buildroot%_bindir/umbriel completions fish > %buildroot%_datadir/fish/vendor_completions.d/umbriel.fish
%buildroot%_bindir/umbriel completions zsh > %buildroot%_datadir/zsh/site-functions/_umbriel

%check
%__meson test \
         --num-processes 1 \
         --print-errorlogs -C %__builddir \
%ifarch %ix86
         --exclude "umbriel:scrolling-layout" \
         --exclude "umbriel:floating" \
         --exclude "umbriel:preset-cycle" \
         --exclude "umbriel:config-load" \
         --exclude "umbriel:config-resolve" \
%endif
         --exclude "umbriel:completion"

%files
%doc LICENSE README.md docs
%_bindir/start-umbriel
%_bindir/umbriel
%exclude /usr/lib/dinit.d/user/umbriel
%exclude /usr/lib/dinit.d/user/umbriel-session
%_userunitdir/umbriel-session.target
%_userunitdir/umbriel-shutdown.target
%_userunitdir/umbriel.service
%dir %_datadir/umbriel
%_datadir/umbriel/config.toml
%dir %_datadir/umbriel/effects
%dir %_datadir/umbriel/effects/animation
%dir %_datadir/umbriel/effects/animation/reveal
%_datadir/umbriel/effects/animation/reveal/effect.toml
%_datadir/umbriel/effects/animation/reveal/shader.glsl
%dir %_datadir/umbriel/effects/animation/squash
%_datadir/umbriel/effects/animation/squash/effect.toml
%_datadir/umbriel/effects/animation/squash/shader.glsl
%dir %_datadir/umbriel/effects/animation/workspace_wipe
%_datadir/umbriel/effects/animation/workspace_wipe/effect.toml
%_datadir/umbriel/effects/animation/workspace_wipe/shader.glsl
%dir %_datadir/umbriel/effects/border
%dir %_datadir/umbriel/effects/border/audio
%_datadir/umbriel/effects/border/audio/effect.toml
%_datadir/umbriel/effects/border/audio/shader.glsl
%dir %_datadir/umbriel/effects/border/pulse
%_datadir/umbriel/effects/border/pulse/effect.toml
%_datadir/umbriel/effects/border/pulse/shader.glsl
%dir %_datadir/umbriel/effects/cursor
%dir %_datadir/umbriel/effects/cursor/glow
%_datadir/umbriel/effects/cursor/glow/effect.toml
%_datadir/umbriel/effects/cursor/glow/shader.glsl
%dir %_datadir/umbriel/effects/cursor/trail-path
%_datadir/umbriel/effects/cursor/trail-path/effect.toml
%_datadir/umbriel/effects/cursor/trail-path/shader.glsl
%dir %_datadir/umbriel/effects/cursor/trail
%_datadir/umbriel/effects/cursor/trail/effect.toml
%_datadir/umbriel/effects/cursor/trail/shader.glsl
%dir %_datadir/umbriel/effects/screen
%dir %_datadir/umbriel/effects/screen/vignette
%_datadir/umbriel/effects/screen/vignette/effect.toml
%_datadir/umbriel/effects/screen/vignette/shader.glsl
%dir %_datadir/umbriel/effects/window
%dir %_datadir/umbriel/effects/window/scanlines
%_datadir/umbriel/effects/window/scanlines/effect.toml
%_datadir/umbriel/effects/window/scanlines/shader.glsl
%_datadir/wayland-sessions/umbriel.desktop
%_datadir/bash-completion/completions/umbriel
%_datadir/fish/vendor_completions.d/umbriel.fish
%_datadir/zsh/site-functions/_umbriel

%changelog
* Wed Dec 16 2026 Nikolay Strelkov <snk@altlinux.org> 1.1.0-alt1
- New version 1.1.0.

* Sun Dec 13 2026 Nikolay Strelkov <snk@altlinux.org> 1.0.0-alt1
- Initial build for Sisyphus
