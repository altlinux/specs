%define _unpackaged_files_terminate_build 1
%define sover 3

Name: klish
Version: 3.2.0
Release: alt2

Summary: A framework for implementing a CISCO-like or Juniper-like CLI on UNIX systems

Group: System/Configuration/Other
License: BSD-like
Url: https://src.libcode.org/pkun/klish
Vcs: https://src.libcode.org/pkun/klish

Packager: Paul Wolneykien <manowar@altlinux.org>

Source0: %name-%version.tar
Source1: klishd.sysvinit
Source2: klishd.service

Patch0: klish-dont-log-start-on-fail.patch
Patch100: %name-%version-alt.patch

BuildRequires: libfaux-devel libxml2-devel

%add_verify_elf_skiplist %_libdir/lib%name-*.so
%add_verify_elf_skiplist %_libdir/lib%name-*.so.*

Requires: lib%name%sover = %EVR
Requires: %name-plugins = %EVR

%description
The klish is a framework for implementing a CISCO-like or Juniper-like
CLI on UNIX systems. It is configurable by XML files. The KLISH stands
for Kommand Line Interface Shell.

%package -n lib%name%sover
Group: System/Configuration/Other
License: BSD-like
Summary: The base library of KLISH -- a CISCO-like or Juniper-like CLI on UNIX systems

%description -n lib%name%sover
The klish is a framework for implementing a CISCO-like or Juniper-like
CLI on a UNIX systems. It is configurable by XML files. The KLISH
stands for Kommand Line Interface Shell.

This package contains the base library of KLISH.

%package -n lib%name-devel
Group: System/Configuration/Other
License: BSD-like
Summary: The base library of KLISH -- a CISCO-like or Juniper-like CLI on UNIX systems

%description -n lib%name-devel
The klish is a framework for implementing a CISCO-like or Juniper-like
CLI on a UNIX systems. It is configurable by XML files. The KLISH
stands for Kommand Line Interface Shell.

This package contains the development files for the base library of KLISH.

%package plugins
Group: System/Configuration/Other
License: BSD-like
Summary: The set of standard plugins for KLISH -- a CISCO-like or Juniper-like CLI on UNIX systems
Requires: lib%name%sover = %EVR

%description plugins
The klish is a framework for implementing a CISCO-like or Juniper-like
CLI on a UNIX systems. It is configurable by XML files. The KLISH
stands for Kommand Line Interface Shell.

This package contains the set of standard plugins for KLISH.

%package libtinyrl
Group: System/Configuration/Other
License: BSD-like
Summary: A readline replacement library used by KLISH -- a CISCO-like or Juniper-like CLI on UNIX systems

%description libtinyrl
The klish is a framework for implementing a CISCO-like or Juniper-like
CLI on a UNIX systems. It is configurable by XML files. The KLISH
stands for Kommand Line Interface Shell.

This package contains the "Tiny Readline" library -- a readline
replacement library used by KLISH.

%package libtinyrl-devel
Group: System/Configuration/Other
License: BSD-like
Summary: A readline replacement library used by KLISH -- a CISCO-like or Juniper-like CLI on UNIX systems.

%description libtinyrl-devel
The klish is a framework for implementing a CISCO-like or Juniper-like
CLI on a UNIX systems. It is configurable by XML files. The KLISH
stands for Kommand Line Interface Shell.

This package contains development files for the "Tiny Readline"
library -- a readline replacement library used by KLISH.

%prep
%setup -q -n %name-%version
%autopatch -p1

%build
%autoreconf
%configure \
    --disable-static \
    --with-libxml2 \
    %nil
%make_build

%install
%makeinstall_std

# Delete static stuff:
rm -fv %buildroot%_libdir/libklish-helper-xml.a

# Move the daemon to %_sbindir
mkdir -p %buildroot%_sbindir
mv -v %buildroot%_bindir/klishd %buildroot%_sbindir/

# Create the configuration directory with a README file:
mkdir -p %buildroot%_sysconfdir/%name
echo "See the example files in %_docdir/%name-%version." >%buildroot%_sysconfdir/%name/README

# Install the service scripts:
install -D -m0755 %SOURCE1 %buildroot%_initdir/klishd
install -D -m0644 %SOURCE2 %buildroot%_unitdir/klishd.service

%post
%post_service %name

%preun
%preun_service %name

%files
%doc LICENCE README.md CHANGES.md docs/*.md docs/*.png
%doc klish.xsd *.conf examples
%_bindir/klish
%_sbindir/klishd
%dir %_sysconfdir/%name
%_sysconfdir/%name/README
%_initdir/klishd
%_unitdir/klishd.service

%files -n lib%name%sover
%_libdir/lib%name.so.%sover
%_libdir/lib%name.so.%sover.*

%files -n lib%name-devel
%dir %_includedir/klish
%_includedir/klish/*.h
%_libdir/lib%name.so

%files plugins
%_libdir/libklish-*.so
%_libdir/libklish-*.so.*

%files libtinyrl
%_libdir/libtinyrl*.so.*

%files libtinyrl-devel
%dir %_includedir/tinyrl
%_includedir/tinyrl/*.h
%_libdir/libtinyrl*.so

%changelog
* Wed Dec 09 2026 Paul Wolneykien <manowar@altlinux.org> 3.2.0-alt2
- Fix: Don't report successful daemon start on error.
- Add some daemon init scripts (SysV-init and systemd).

* Tue Dec 08 2026 Paul Wolneykien <manowar@altlinux.org> 3.2.0-alt1
- New version 3.2.0.

* Tue Oct 19 2021 Paul Wolneykien <manowar@altlinux.org> 2.2.4-alt2
- Package the /usr/include/* dirs.

* Tue Oct 19 2021 Paul Wolneykien <manowar@altlinux.org> 2.2.4-alt1
- New version 2.2.4.
- Update paths of the libraries (now they are in %%_libdir).
- Disable static.

* Mon Jul 28 2014 Paul Wolneykien <manowar@altlinux.org> 1.6.8-alt2
- FR fix: Include the klish-specific examples into the doc package
  (closes #30209).

* Thu Jul 10 2014 Paul Wolneykien <manowar@altlinux.org> 1.6.8-alt1
- Freshed up to v1.6.8 with the help of cronbuild and update-source-functions.

