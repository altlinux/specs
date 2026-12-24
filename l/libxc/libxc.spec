Name:     libxc
Version:  7.2.2
Release:  alt1

Summary:  Library of exchange-correlation functionals for density-functional theory
License:  MPL-2.0
Group:    Sciences/Chemistry
URL:      https://www.tddft.org/programs/libxc/
VCS:      https://gitlab.com/libxc/libxc

Packager: Andrey Cherepanov <cas@altlinux.org>

Source:   %name-%version.tar

BuildRequires: gcc-fortran

%description
Libxc is a library of exchange-correlation functionals for density-functional
theory. The aim is to provide a portable, well tested and reliable set of
exchange and correlation functionals that can be used by a variety of programs.

%package devel
Summary: Development files for %name
Group: Development/C

%description devel
%{summary}.

%prep
%setup

%build
%autoreconf
%configure \
    --enable-shared \
    --disable-static
%make_build

%install
%makeinstall_std

%files
%doc README.md AUTHORS
%_bindir/xc-info
%_libdir/*.so.*

%files devel
%_libdir/*.so
%_includedir/*
%_pkgconfigdir/*.pc

%changelog
* Thu Dec 24 2026 Andrey Cherepanov <cas@altlinux.org> 7.2.2-alt1
- New version.

* Sun Dec 13 2026 Andrey Cherepanov <cas@altlinux.org> 7.2.1-alt1
- New version.

* Thu Dec 10 2026 Andrey Cherepanov <cas@altlinux.org> 7.2.0-alt1
- New version.

* Fri Jul 24 2026 Andrey Cherepanov <cas@altlinux.org> 7.1.2-alt1
- New version.

* Sun Jul 19 2026 Andrey Cherepanov <cas@altlinux.org> 7.1.0-alt1
- New version.

* Fri Oct 11 2024 Andrey Cherepanov <cas@altlinux.org> 7.0.0-alt1
- New version.

* Mon Jun 26 2023 Andrey Cherepanov <cas@altlinux.org> 6.2.2-alt1
- New version.

* Sat May 27 2023 Andrey Cherepanov <cas@altlinux.org> 6.2.0-alt1
- New version.

* Wed Jan 11 2023 Andrey Cherepanov <cas@altlinux.org> 6.1.0-alt1
- New version.

* Mon Oct 17 2022 Andrey Cherepanov <cas@altlinux.org> 6.0.0-alt1
- New version.

* Mon Jun 06 2022 Andrey Cherepanov <cas@altlinux.org> 5.2.3-alt1
- Initial build for Sisyphus.
