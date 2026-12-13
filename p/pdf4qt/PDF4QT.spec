%define _unpackaged_files_terminate_build 1
%define soname 1

Name: pdf4qt
Version: 1.7.2.0
Release: alt1

Summary: Open source PDF editor

License: MIT
Group: Office

Url: https://jakubmelka.github.io
Vcs: https://github.com/JakubMelka/PDF4QT

ExcludeArch: i586

Source: %name-%version.tar

BuildRequires(Pre): rpm-macros-cmake
BuildRequires: cmake
BuildRequires: clang qt6-base-devel
BuildRequires: qt6-tools-devel
BuildRequires: qt6-svg-devel
BuildRequires: qt6-speech-devel
BuildRequires: libcups-devel
BuildRequires: zlib-devel
BuildRequires: libfreetype-devel
BuildRequires: libopenjpeg2.0-devel
BuildRequires: openjpeg-tools2.0
BuildRequires: libjpeg-devel
BuildRequires: blend2d-devel
BuildRequires: liblcms2-devel
BuildRequires: tbb-devel
BuildRequires: libClipper2-devel
%ifarch %e2k
BuildRequires: clang
%endif

%description
%summary.

%package devel
Group:Development/C++
Summary: Development files for %name
%description devel
This package contains libraries and header files for
developing applications that use %name.

%package -n libpdf4qtlibcore%soname
Group: System/Libraries
Summary: %name library
Obsoletes: libpdf4qtlibcore <= 1.5.3.0-alt1
%description -n libpdf4qtlibcore%soname
%name library.

%package -n libpdf4qtlibwidgets%soname
Group: System/Libraries
Summary: %name library
Obsoletes: libpdf4qtlibwidgets <= 1.5.3.0-alt1
%description -n libpdf4qtlibwidgets%soname
%name library.

%package -n libpdf4qtlibgui%soname
Group: System/Libraries
Summary: %name library
%description -n libpdf4qtlibgui%soname
%name library.

%prep
%setup
#fix: start app from LaunchPad
subst 's|QString("./%1")|QString("/usr/bin/%1")|' Pdf4QtLaunchPad/launchapplication.cpp
#fix: load plugins
subst 's|"lib"|"lib64"|' Pdf4QtLibGui/pdfprogramcontroller.cpp
#fix: load translations
subst 's|applicationDirectory.absolutePath()|"%_datadir/pdf4qt/translations/"|' Pdf4QtLibCore/sources/pdfapplicationtranslator.cpp

%ifarch %e2k
# error: use of overloaded operator '[]' is ambiguous
sed -i 's/content\[position\])/content[(qsizetype)position])/' Pdf4QtLibCore/sources/pdfpagecontentprocessor.cpp
# must link with TBB, even if compiler is not GCC
sed -i 's/LINUX_GCC/true/' {,Pdf4QtLib{Core,Widgets}/}CMakeLists.txt
%endif

%build
%add_optflags -Wno-narrowing
%cmake -DCMAKE_BUILD_TYPE=Release \
%ifarch %e2k
	-DCMAKE_C{_COMPILER=clang,XX_COMPILER=clang++} \
	-DCMAKE_C{,XX}_FLAGS_RELEASE="-O2 -DNDEBUG" \
%endif
	%nil
%cmake_build

%install
%cmake_install

%files
%doc *.md *.txt LICENSE
%_bindir/*
%_libdir/%name
%_datadir/applications/*.desktop
%_iconsdir/hicolor/*/apps/*
%_datadir/metainfo/*.appdata.xml
%_datadir/%name

%files devel
%_includedir/*/*.h
%_libdir/libPdf4QtLibCore.so
%_libdir/libPdf4QtLibWidgets.so
%_libdir/libPdf4QtLibGui.so

%files -n libpdf4qtlibgui%soname
%_libdir/libPdf4QtLibGui.so.%{soname}.*

%files -n libpdf4qtlibcore%soname
%_libdir/libPdf4QtLibCore.so.%{soname}.*

%files -n libpdf4qtlibwidgets%soname
%_libdir/libPdf4QtLibWidgets.so.%{soname}.*

%changelog
* Mon Dec 14 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.7.2.0-alt1
- 1.7.1.0 -> 1.7.2.0

* Wed Nov 25 2026 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 1.7.1.0-alt2
- e2k build fix

* Wed Nov 18 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.7.1.0-alt1
- 1.7.0.0 -> 1.7.1.0

* Mon Nov 09 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.7.0.0-alt1
- 1.6.0.0 -> 1.7.0.0

* Fri Jul 17 2026 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 1.6.0.0-alt2
- e2k build fix

* Mon Jun 15 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.6.0.0-alt1
- 1.5.3.1 -> 1.6.0.0

* Mon Jan 26 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.5.3.1-alt1
- 1.5.3.0 -> 1.5.3.1

* Mon Jan 19 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.5.3.0-alt1
- 1.5.2.0 -> 1.5.3.0

* Tue Nov 04 2025 Aleksandr Shamaraev <shad@altlinux.org> 1.5.2.0-alt2
- fix: build with new blend2d 0.21.2

* Wed Oct 08 2025 Aleksandr Shamaraev <shad@altlinux.org> 1.5.2.0-alt1
- Initial build for ALT Linux.
