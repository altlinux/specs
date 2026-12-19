%def_disable snapshot
%define _name pwquality
%def_enable python_bindings

Name: lib%_name
Version: 1.5.0
Release: alt1

Summary: A library for password generation and password quality checking
License: BSD or GPL-2.0-or-later
Group: System/Libraries
Url: https://github.com/%name/%name/
Vcs: https://github.com/libpwquality/libpwquality.git

%if_disabled snapshot
Source: %url/releases/download/%name-%version/%name-%version.tar.bz2
%else
Source: %name-%version.tar
%endif

Provides: pam_%_name = %EVR
Requires: cracklib-words pam

BuildRequires(pre): rpm-macros-pam %{?_enable_python_bindings:rpm-build-python3}
BuildRequires: cracklib-devel pam-devel
BuildRequires: /usr/bin/pod2man
%{?_enable_python_bindings:BuildRequires: python3-devel python3(build)
BuildRequires: python3(setuptools) python3(installer)}

%description
This is a library for password quality checks and generation of random
passwords that pass the checks.
This library uses the cracklib and cracklib dictionaries to perform some
of the checks.

%package devel
Group: Development/C
Summary: Develompent files for %name
Requires: %name = %EVR

%description devel
Files needed for development of applications using the %name library.
See the pwquality.h header file for the API.

%package -n python3-module-%_name
Group: Development/Python
Summary: Python3 bindings for the %_name library
Requires: %name = %EVR

%description -n python3-module-%_name
This is %_name Python3 module that provides Python3 bindings for the
%_name library. These bindings can be used for easy password
quality checking and generation of random pronounceable passwords from
Python3 applications.

%prep
%setup

%build
%autoreconf
%configure \
    --disable-static \
    --with-securedir=%_pam_modules_dir \
    --with-sconfigdir=%_sysconfdir/security \
    %{?_disable_python_bindings:--disable-python-bindings} \
    %{?_enable_python_bindings:--with-python-binary=python3 \
    --with-pythonsitedir=%python3_sitelibdir}
%nil
%make_build

%install
%makeinstall_std

# relocate %name.so.1 to %_lib
mkdir -p %buildroot/%_lib
mv %buildroot/%_libdir/%name.so.1* %buildroot/%_lib/
ln -sf ../../%_lib/%name.so.1 %buildroot%_libdir/%name.so

# create config directory under %_sysconfdir/security
mkdir -p %buildroot/%_sysconfdir/security/%_name.conf.d

%find_lang %name

%check
%make check

%files -f libpwquality.lang
%_bindir/pwmake
%_bindir/pwscore
%_pam_modules_dir/pam_pwquality.so
/%_lib/%name.so.*
%config(noreplace) %_sysconfdir/security/%_name.conf
%dir %_sysconfdir/security/%_name.conf.d
%_man1dir/*
%_man5dir/*
%_man8dir/*
%doc COPYING README NEWS AUTHORS

%exclude %_pam_modules_dir/*.la

%files devel
%_includedir/%_name.h
%_libdir/%name.so
%_pkgconfigdir/%_name.pc
%_man3dir/pwquality.3.*

%{?_enable_python_bindings:
%files -n python3-module-%_name
%python3_sitelibdir/%{_name}*.so
%python3_sitelibdir/%{pyproject_distinfo %_name}
}

%changelog
* Sat Dec 19 2026 Yuri N. Sedunov <aris@altlinux.org> 1.5.0-alt1
- 1.5.0

* Tue Dec 19 2023 Yuri N. Sedunov <aris@altlinux.org> 1.4.5-alt2
- updated to 1.4.5-9-g3061819 (ported to setuptools instead of distutils)

* Fri Nov 18 2022 Yuri N. Sedunov <aris@altlinux.org> 1.4.5-alt1
- 1.4.5
- removed obsolete python2 part

* Mon Oct 26 2020 Yuri N. Sedunov <aris@altlinux.org> 1.4.4-alt1
- 1.4.4

* Fri Nov 01 2019 Yuri N. Sedunov <aris@altlinux.org> 1.4.2-alt1
- 1.4.2
- disabled python2 module

* Fri Oct 04 2019 Yuri N. Sedunov <aris@altlinux.org> 1.4.1-alt1
- 1.4.1

* Fri Mar 23 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 1.4.0-alt1.1
- (NMU) Rebuilt with python-3.6.4.

* Tue May 30 2017 Yuri N. Sedunov <aris@altlinux.org> 1.4.0-alt1
- 1.4.0

* Thu Mar 17 2016 Ivan Zakharyaschev <imz@altlinux.org> 1.3.0-alt1.1
- (NMU) rebuild with python3-3.5 & rpm-build-python3-0.1.10
  (for ABI dependence and new python3(*) reqs)

* Mon Jul 27 2015 Yuri N. Sedunov <aris@altlinux.org> 1.3.0-alt1
- 1.3.0

* Mon Aug 25 2014 Yuri N. Sedunov <aris@altlinux.org> 1.2.4-alt1
- 1.2.4
- new python3 subpackage

* Sat Jan 04 2014 Yuri N. Sedunov <aris@altlinux.org> 1.2.3-alt1
- 1.2.3

* Mon Aug 26 2013 Yuri N. Sedunov <aris@altlinux.org> 1.2.2-alt1
- 1.2.2

* Thu Jun 13 2013 Yuri N. Sedunov <aris@altlinux.org> 1.2.1-alt1
- 1.2.1

* Fri Sep 14 2012 Yuri N. Sedunov <aris@altlinux.org> 1.2.0-alt1
- 1.2.0

* Wed Jun 06 2012 Yuri N. Sedunov <aris@altlinux.org> 1.1.0-alt1
- first build for Sisyphus

