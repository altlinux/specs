%define APP_ID io.github.nokse22.Exhibit
%def_with check

Name:    exhibit
Version: 1.6.1
Release: alt1

Summary: 3D models viewer
License: GPL-3.0-or-later
Group:   Graphics
Url:     https://github.com/Nokse22/Exhibit
VCS:     https://github.com/Nokse22/Exhibit

BuildArch: noarch

Source: %name-%version.tar

Patch1: exhibit-1.6.0-config-path.patch
Patch2: exhibit-1.6.0-meson-build.patch
Patch3: exhibit-1.6.1-f3d4-api.patch
Patch4: exhibit-1.6.1-version.patch
Patch5: exhibit-1.6.1-glarea-context.patch
Patch6: exhibit-1.6.1-scene-load.patch
Patch7: exhibit-1.6.1-point-sprites.patch
Patch8: exhibit-1.6.1-configs-folder.patch

Requires: python3-base >= 3.12
Requires: python3-module-f3d >= 4.0.1
Requires: libgtk4-gir >= 4.15.2
Requires: libadwaita-gir >= 1.6
Requires: libepoxy

BuildRequires(pre): rpm-build-python3
BuildRequires(pre): meson
BuildRequires: python3-base >= 3.12
BuildRequires: libgtk4-devel >= 4.15.2
BuildRequires: libadwaita-devel >= 1.6
BuildRequires: %_bindir/appstreamcli blueprint-compiler
BuildRequires: itstool
BuildRequires: gettext-tools
BuildRequires: desktop-file-utils


%description
View 3D models, powered by the F3D library that supports many file formats,
from digital content to scientific datasets (including glTF, USD, STL, STEP,
PLY, OBJ, FBX, Alembic).

%prep
%setup

%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
%patch7 -p1
%patch8 -p1

%build
%meson
%meson_build

%install

%meson_install
%find_lang %name

%check
%meson_test

%files -f %name.lang
%doc COPYING README.md
%python3_sitelibdir/%name
%_bindir/%name
%_desktopdir/%APP_ID.desktop
%_datadir/help/C/%name
%_datadir/%name
%_datadir/mime/*
%_datadir/glib-2.0/schemas/%APP_ID.gschema.xml
%_iconsdir/hicolor/*
%_datadir/metainfo/%APP_ID.metainfo.xml


%changelog
* Wed Dec 09 2026 Valentin Sokolov <sova@altlinux.org> 1.6.1-alt1
- Updated to upstream tag v1.6.1.
- Adapted options and animation to the system F3D 4 library.
- Fixed the GtkGLArea context lifecycle and depth framebuffer format.
- Created the user HDRI thumbnail directory.
- Ran upstream metadata validation tests.
- Used ALT patch naming conventions.
- Kept the current model on file loading errors.
- Fixed point sprite type selection.
- Fixed the configuration folder action.

* Fri Mar 06 2026 Valentin Sokolov <sova@altlinux.org> 1.6.0-alt2
- Updated to upstream tag v1.6.0.

* Thu Jan 22 2026 Valentin Sokolov <sova@altlinux.org> 1.6.0-alt1.g656eaea.7
- Update to version 1.6.0

* Mon Apr 29 2025 Valentin Sokolov <sova@altlinux.org> 1.5.0-alt1.e08cb9b.1
- Initial build for Sisyphus
