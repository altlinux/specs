%define _unpackaged_files_terminate_build 1
%define soversion 8.1

Name: hashcat
Version: 8.1.0
Release: alt1

Summary: Advanced password recovery utility
Group: System/Base
License: MIT
Url: https://hashcat.net
VCS: https://github.com/hashcat/hashcat

Source: %name-%version.tar

BuildRequires: gcc-c++
BuildRequires: ocl-icd
BuildRequires: zlib-devel
BuildRequires: opencl-headers
BuildRequires: libxxhash-devel
BuildRequires: libminizip-ng-compat-devel
BuildRequires: rpm-build-python3

# we disable unrar, so suppress headers depending on it
%add_findreq_skiplist %_includedir/%name/emu_inc*
# we dont have fully packaged lzma-sdk, so suppress headers depending on it
%add_findreq_skiplist %_includedir/%name/types.h %_includedir/%name/ext_lzma.h
# we dont want to make dependencies based on extra tools
%add_findprov_skiplist %_datadir/%name/tools/*
%add_findreq_skiplist %_datadir/%name/tools/*

# compiling for big-endian and ix86 architectures is not supported by upstream
ExcludeArch: ppc64le, %ix86

%description
Hashcat is the world's fastest and most advanced password recovery utility,
supporting five unique modes of attack for over
300 highly-optimized hashing algorithms.
Hashcat currently supports CPUs, GPUs, and other hardware accelerators on
Linux, Windows, and macOS, and has facilities to help
enable distributed password cracking.

%package cpu
Summary: Advanced password recovery utility - requirements to run on CPU
Group: System/Base
Requires: %name
Requires: pocl-opencl-icd
Requires: binutils
Requires: ocl-icd
Requires: gcc

%description cpu
%summary.

%package -n lib%name%soversion
Summary: Advanced password recovery utility - library
Group: System/Libraries

%description -n lib%name%soversion
Hashcat is the world's fastest and most advanced password recovery utility,
supporting five unique modes of attack for over
300 highly-optimized hashing algorithms.
Hashcat currently supports CPUs, GPUs, and other hardware accelerators on
Linux, Windows, and macOS, and has facilities to help
enable distributed password cracking.

%package -n lib%name-devel
Summary: Advanced password recovery utility - development files
Group: Development/C

%description -n lib%name-devel
%summary.

%package docs
Summary: Advanced password recovery utility - documentation
Group: Development/Documentation
BuildArch: noarch

%description docs
%summary.

# use system deps and usrmerged folders
%global mflags PREFIX=%prefix SHARED=1 SHARED_FOLDER=%_libdir/%name ENABLE_UNRAR=0
%global mflags %mflags LIBRARY_FOLDER=%_libdir DOCUMENT_FOLDER=%_datadir/%name
%global mflags %mflags USE_SYSTEM_XXHASH=1 USE_SYSTEM_OPENCL=1 USE_SYSTEM_ZLIB=1

%prep
%setup

# change flags to keep debuginfo
sed -i 's|+= -s|+= -g|' src/Makefile
sed -i 's|+= -O2|+= -O2 -g|' src/Makefile

# we use system deps, so remove bundled ones
rm -rf deps/{OpenCL-Headers,unrar,xxHash,zlib}

%build
export LD_LIBRARY_PATH=%_builddir/%name-%version
sed -i '1707s|.*|\t@true|' src/Makefile
sed -i 's| install_module_cache||' src/Makefile
sed -i 's| -Wl,-rpath,\$(LIBRARY_FOLDER)||g' src/Makefile
%make_build %mflags

%install
export LD_LIBRARY_PATH=%_builddir/%name-%version
%makeinstall_std %mflags

# install bash completion
install -D -m 0644 extra/tab_completion/hashcat.sh %buildroot%_datadir/bash-completion/completions/hashcat

# remove installed docs, tools and bash completion
rm -r %buildroot%_datadir/hashcat/docs
rm -r %buildroot%_bindir/*.py
rm -r %buildroot%_bindir/*.pl
rm -r %buildroot%_datadir/hashcat/extra/tab_completion

%files
%_bindir/hashcat
%_libdir/hashcat
%_datadir/hashcat
%_datadir/bash-completion/completions/hashcat
%_man1dir/*

%files cpu
%files -n lib%name%soversion
%_libdir/libhashcat.so.%soversion

%files -n lib%name-devel
%_libdir/libhashcat.so
%_includedir/*

%files docs
%doc docs/*

%changelog
* Wed Dec 16 2026 Denis Rastyogin <gerben@altlinux.org> 8.1.0-alt1
- Updated to 8.1.0.

* Fri Mar 27 2026 Denis Rastyogin <gerben@altlinux.org> 7.1.2-alt1
- Updated to 7.1.2.

* Wed Jul 31 2024 Alexander Kuznetsov <kuznetsovam@altlinux.org> 6.2.6-alt3
- Install bash completion.
- Add separate package with CPU requirements.

* Tue Jul 30 2024 Alexander Kuznetsov <kuznetsovam@altlinux.org> 6.2.6-alt2
- Drop extra dependencies.

* Tue Jul 16 2024 Alexander Kuznetsov <kuznetsovam@altlinux.org> 6.2.6-alt1
- New spec.
- Update to 6.2.6.
- Split lib, devel and docs packages.

* Mon Dec 07 2015 Michael Shigorin <mike@altlinux.org> 2.00-alt1
- initial build for ALT Linux Sisyphus (based on openSUSE package)
