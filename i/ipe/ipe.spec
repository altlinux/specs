%define _unpackaged_files_terminate_build 1

%ifarch %ix86 riscv64
%def_without check
%else
%def_with check
%endif

Name: ipe
Version: 7.3.2
Release: alt2

Summary: Ipe extensible drawing editor
License: GPL-3.0-or-later
Group: Publishing
Url: https://ipe.otfried.org
Vcs: https://github.com/otfried/ipe

Source: %name-%version.tar

Patch: %name-%version-%release.patch

BuildRequires: pkgconfig(Qt6Gui)
BuildRequires: pkgconfig(lua5.5)
BuildRequires: pkgconfig(gsl)
BuildRequires: pkgconfig(libspiro)
BuildRequires: pkgconfig(libpng)
BuildRequires: pkgconfig(zlib)
BuildRequires: pkgconfig(libjpeg)
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(QtSpell-qt6)
BuildRequires: qt6-base-devel

%if_with check
BuildRequires: lua5.5
BuildRequires: xmlstarlet
%endif

Requires: texlive
Requires: texlive-dist
Requires: libqt6-svg

%description
Ipe is the extensible drawing editor. Ipe allows you to create
figures in PDF format, for inclusion into LaTeX (or plain TeX)
documents as well as stand-alone PDF documents, for instance to print
transparencies or for on-line presentations.

%package devel
Summary: Development files and documentation for designing Ipelets
Group: Development/Other
Requires: %name = %{version}-%{release}
Requires: qt6-base-devel

%description devel
This packages contains the files necessary to develop Ipelets, which are
plugins for the Ipe editor.

%prep
%setup
%patch -p1
sed -i "s|application/pdf;||" doc/org.otfried.Ipe.desktop

%build
pushd src
%make_build \
            LUA=lua5.5 \
            LUA_CFLAGS="`pkg-config --cflags lua-5.5`" \
            LUA_LIBS="`pkg-config --libs lua-5.5`" \
            IPEPREFIX="%_prefix" \
            MOC="%_libdir/qt6/libexec/moc" \
            IPELETDIR="%_libdir/%name/%version/ipelets" \
            IPECURL=1 \
            IPEGSL=1 \
            IPE_SPELLCHECK=1 \
            IPEUI=QT
popd

%install
pushd src
%makeinstall_std \
                 LUA=lua5.5 \
                 INSTALL_ROOT=%buildroot \
                 IPEPREFIX="%_prefix" \
                 IPELIBDIR="%_libdir" \
                 IPELETDIR="%_libdir/%name/%version/ipelets" \
                 IPEUI=QT
popd

%check
make LD_LIBRARY_PATH="%buildroot%_libdir" IPEPREFIX="%_prefix" IPEUI=QT -C src/ipelua test
make IPEPREFIX="%_prefix" IPEUI=QT -C src/ipelua checkdocs
make IPEPREFIX="%_prefix" IPEUI=QT -C src/ipelua doctest
LD_LIBRARY_PATH="%buildroot%_libdir" tests/fileformat/run-tests.sh build/bin

%files
%doc README.md doc/gpl.txt
%_bindir/ipe
%_bindir/ipe6upgrade
%_bindir/ipecurl
%_bindir/ipeextract
%_bindir/iperender
%_bindir/iperender-par
%_bindir/ipescript
%_bindir/ipetoipe
%_bindir/ipepresenter
%_libdir/libipe.so.%{version}
%_libdir/libipeui.so.%{version}
%_libdir/libipecairo.so.%{version}
%_libdir/libipecanvas.so.%{version}
%_libdir/libipelua.so.%{version}
%dir %_libdir/%name
%dir %_libdir/%name/%version
%dir %_libdir/%name/%version/ipelets
%_libdir/%name/%version/ipelets/*
%dir %_datadir/%name
%dir %_datadir/%name/%version
%_datadir/%name/%version/icons
%_datadir/%name/%version/lua
%_datadir/%name/%version/scripts
%_datadir/%name/%version/styles
%_desktopdir/*.desktop
%_iconsdir/hicolor/*/apps/*.png
%_iconsdir/hicolor/scalable/apps/*.svg
%_man1dir/ipe.1.*
%_man1dir/ipe6upgrade.1.*
%_man1dir/ipeextract.1.*
%_man1dir/iperender.1.*
%_man1dir/ipescript.1.*
%_man1dir/ipetoipe.1.*

%files devel
%_includedir/*.h
%_libdir/libipe.so
%_libdir/libipeui.so
%_libdir/libipecairo.so
%_libdir/libipecanvas.so
%_libdir/libipelua.so

%changelog
* Wed Dec 30 2026 Nikolay Strelkov <snk@altlinux.org> 7.3.2-alt2
- Added libqt6-svg to Requires for icons.

* Tue Dec 29 2026 Nikolay Strelkov <snk@altlinux.org> 7.3.2-alt1
- New version 7.3.2.

* Sun Nov 15 2026 Nikolay Strelkov <snk@altlinux.org> 7.2.30-alt2
- Fixed FTBFS.

* Sat Feb 14 2026 Nikolay Strelkov <snk@altlinux.org> 7.2.30-alt1
- Initial build for Sisyphus
