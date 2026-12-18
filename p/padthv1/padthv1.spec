Name: padthv1
Version: 1.5.3
Release: alt1

Summary: Polyphonic additive synthesizer
License: GPL-2.0
Group: Sound
Url: https://padthv1.sourceforge.io/

Source: %name-%version-%release.tar

BuildRequires: cmake gcc-c++
BuildRequires: pkgconfig(alsa)
BuildRequires: pkgconfig(fftw3f)
BuildRequires: pkgconfig(jack)
BuildRequires: pkgconfig(liblo)
BuildRequires: pkgconfig(lv2)
BuildRequires: pkgconfig(Qt6)
BuildRequires: pkgconfig(Qt6Gui)
BuildRequires: pkgconfig(Qt6Svg)
BuildRequires: pkgconfig(Qt6Widgets)
BuildRequires: pkgconfig(Qt6Xml)

%package -n lv2-padthv1-plugin
Summary: Polyphonic additive synthesizer -- LV2 plugin
Group: Sound


%define desc\
An old-school polyphonic additive synthesizer with stereo fx,\
based on the PADsynth algorithm, by Paul Nasca, as a special\
variant of additive synthesis.

%description %desc
%description -n lv2-padthv1-plugin %desc
This package contains LV2 plugin.

%prep
%setup

%build
%cmake
%cmake_build

%install
%cmake_install

%files
%doc LICENSE README
%_bindir/padthv1_jack
%_datadir/padthv1
%_datadir/metainfo/*.xml
%_datadir/mime/packages/*.xml
%_desktopdir/*.desktop
%_iconsdir/*/*/*/*.png
%_iconsdir/*/*/*/*.svg
%_man1dir/*.1*

%files -n lv2-padthv1-plugin
%_libdir/lv2/*
%_datadir/padthv1

%changelog
* Fri Dec 18 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.5.3-alt1
- 1.5.3

* Mon Nov 16 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.5.2-alt1
- 1.5.2

* Fri Oct 30 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.5.1-alt1
- 1.5.1

* Wed Sep 16 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.5.0-alt1
- 1.5.0 released

* Wed Sep 02 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.4.3-alt1
- 1.4.3 released

* Mon May 04 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.4.2-alt1
- 1.4.2 released

* Wed Mar 18 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.4.1-alt1
- 1.4.1 released

* Tue Mar 10 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.4.0-alt1
- 1.4.0 released

* Wed May 21 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 1.3.2-alt1
- 1.3.2 released

* Fri Apr 04 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 1.3.1-alt1
- 1.3.1 released

* Fri Jan 17 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 1.3.0-alt1
- 1.3.0 released

* Thu Jan 09 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 1.2.0-alt1
- 1.2.0 released

* Fri Nov 01 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 1.1.3-alt1
- 1.1.3 released

* Thu Oct 03 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 1.1.2-alt1
- 1.1.2 released

* Wed Sep 25 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 1.1.1-alt1
- 1.1.1 released

* Thu Aug 29 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 1.1.0-alt1
- 1.1.0 released

* Fri Jun 21 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 1.0.0-alt1
- 1.0.0 released

* Fri Apr 12 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 0.9.90-alt1
- 0.9.90 released

* Thu Mar 21 2024 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.9.34-alt1
- initial
