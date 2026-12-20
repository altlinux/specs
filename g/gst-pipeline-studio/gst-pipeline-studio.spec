%def_enable snapshot

%define _name GstPipelineStudio
%define ver_major 0.8
%define rdn_name dev.mooday.%_name

%def_disable bootstrap

Name: gst-pipeline-studio
Version: %ver_major.0
Release: alt1

Summary: Draw your own GStreamer pipeline
License: GPL-3.0
Group: Video
Url: https://gitlab.freedesktop.org/dabrain34/GstPipelineStudio

Vcs: https://gitlab.freedesktop.org/dabrain34/GstPipelineStudio.git

%if_disabled snapshot
Source: %url/-/archive/%version/%name-%version.tar.gz
%else
Source: %name-%version.tar
%endif
Source1: %name-%version-cargo.tar

%define glib_ver 2.66
%define gtk_ver 4.22.4
%define adw_ver 1.10
%define gst_ver 1.28.9

Requires(pre): shared-mime-info
Requires: gstreamer1.0-utils gst-devtools
Requires: gst-plugins-base1.0 >= %gst_ver

BuildRequires(pre): rpm-macros-meson rpm-build-xdg
BuildRequires: meson rust-cargo
BuildRequires: pkgconfig(gtk4) >= %gtk_ver
BuildRequires: pkgconfig(libadwaita-1) >= %adw_ver
BuildRequires: pkgconfig(gstreamer-1.0) >= %gst_ver
BuildRequires: pkgconfig(gstreamer-base-1.0)
BuildRequires: pkgconfig(gstreamer-video-1.0)
BuildRequires: pkgconfig(vte-2.91-gtk4)
BuildRequires: pkgconfig(dbus-1)
%{?_enable_check:BuildRequires: /usr/bin/appstreamcli desktop-file-utils}

%description
GstPipelineStudio aims to provide a graphical user interface to the
GStreamer framework. From a first step in the framework with a simple
pipeline to a complex pipeline debugging, the tool provides a friendly
interface to add elements to a pipeline and debug it.

%prep
%setup -n %{?_enable_snapshot:%name}%{?_disable_snapshot:%_name}-%version %{?_disable_bootstrap:-a1}
%{?_enable_bootstrap:
mkdir .cargo
cargo vendor | sed 's/^directory = ".*"/directory = "vendor"/g' > .cargo/config.toml
tar -cf %_sourcedir/%name-%version-cargo.tar .cargo/ vendor/}

%build
%meson -Dprofile=default \
    -Dbuildtype=release
%nil
%meson_build

%install
%meson_install
%find_lang %name

%check
%__meson_test

%files -f %name.lang
%_bindir/%name
%_desktopdir/%rdn_name.desktop
%_iconsdir/hicolor/*/apps/%{rdn_name}*.svg
%_datadir/metainfo/%rdn_name.appdata.xml
%_xdgmimedir/packages/%rdn_name.xml
%doc README* ChangeLog*

%changelog
* Sun Dec 20 2026 Yuri N. Sedunov <aris@altlinux.org> 0.8.0-alt1
- 0.8.0

* Fri Nov 06 2026 Yuri N. Sedunov <aris@altlinux.org> 0.7.3-alt1
- 0.7.3

* Sun Nov 01 2026 Yuri N. Sedunov <aris@altlinux.org> 0.7.2-alt1
- 0.7.2

* Sat Oct 24 2026 Yuri N. Sedunov <aris@altlinux.org> 0.7.1-alt1
- 0.7.1

* Wed Oct 21 2026 Yuri N. Sedunov <aris@altlinux.org> 0.7.0-alt1
- 0.7.0

* Sun Sep 27 2026 Yuri N. Sedunov <aris@altlinux.org> 0.6.0-alt1
- 0.6.0

* Wed Apr 01 2026 Yuri N. Sedunov <aris@altlinux.org> 0.5.1-alt1
- 0.5.1

* Sun Mar 22 2026 Yuri N. Sedunov <aris@altlinux.org> 0.5.0-alt1
- 0.5.0

* Sat Dec 13 2025 Yuri N. Sedunov <aris@altlinux.org> 0.4.0-alt1
- 0.4.0

* Mon Nov 11 2024 Yuri N. Sedunov <aris@altlinux.org> 0.3.6-alt1
- 0.3.6

* Fri Jan 12 2024 Yuri N. Sedunov <aris@altlinux.org> 0.3.5-alt1
- first build for Sisyphus (0.3.5-1-g7a70fee)


