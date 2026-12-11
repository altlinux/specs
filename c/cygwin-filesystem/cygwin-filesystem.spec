Name: cygwin-filesystem
Version: 151
Release: alt1

Summary: Cygwin x86_64 cross compiler filesystem and build environment

License: GPL-2.0-or-later
Group: Development/Other
URL: https://cygwin.com/
BuildArch: noarch
# COPR @cygwin/cygwin; imported from the recorded upstream Git commit.
# Source-script: .gear/get-source.sh
Source: %name-%version.tar
Source1: macros.cygwin64
Source2: toolchain-cygwin64.cmake
Source3: pkgconf-personality-cygwin64
Source4: cygwin64-deps
Source5: cygwin64-deps.files
Source6: cygwin-files.req.list

%description
Filesystem layout and cross build settings for x86_64-pc-cygwin on Linux.

%package -n cygwin64-filesystem
Summary: Cygwin x86_64 sysroot and cross build settings
Group: Development/Other

%description -n cygwin64-filesystem
Directories, RPM macros, CMake toolchain and pkgconf personality for the
x86_64-pc-cygwin cross compiler. Target programs are not run on the host.

%prep
%setup

%install
mkdir -p %buildroot%_prefix/libexec/cygwin/x86_64-pc-cygwin/{bin,lib}
mkdir -p %buildroot%_prefix/libexec/cygwin/x86_64-pc-cygwin/sys-root/usr/{bin,include,lib/pkgconfig,share/pkgconfig}
install -D -m644 %SOURCE1 %buildroot%_rpmmacrosdir/cygwin64
install -D -m644 %SOURCE2 %buildroot%_datadir/cygwin/toolchain-cygwin64.cmake
install -D -m644 %SOURCE3 %buildroot%_datadir/pkgconfig/personality.d/x86_64-pc-cygwin.personality
mkdir -p %buildroot%_bindir
ln -s pkgconf %buildroot%_bindir/x86_64-pc-cygwin-pkg-config
install -m755 %SOURCE4 %buildroot%_prefix/lib/rpm/cygwin64.req
install -m755 %SOURCE4 %buildroot%_prefix/lib/rpm/cygwin64.prov
install -m755 %SOURCE5 %buildroot%_prefix/lib/rpm/cygwin64.req.files
install -m755 %SOURCE5 %buildroot%_prefix/lib/rpm/cygwin64.prov.files
install -m644 %SOURCE6 %buildroot%_prefix/lib/rpm/cygwin-files.req.list

%files -n cygwin64-filesystem
%doc COPYING
%dir %_prefix/libexec/cygwin
%dir %_prefix/libexec/cygwin/x86_64-pc-cygwin
%dir %_prefix/libexec/cygwin/x86_64-pc-cygwin/bin
%dir %_prefix/libexec/cygwin/x86_64-pc-cygwin/lib
%_prefix/libexec/cygwin/x86_64-pc-cygwin/sys-root/
%_rpmmacrosdir/cygwin64
%_datadir/cygwin/
%_datadir/pkgconfig/personality.d/x86_64-pc-cygwin.personality
%_bindir/x86_64-pc-cygwin-pkg-config
%_prefix/lib/rpm/cygwin64.req
%_prefix/lib/rpm/cygwin64.prov
%_prefix/lib/rpm/cygwin64.req.files
%_prefix/lib/rpm/cygwin64.prov.files
%_prefix/lib/rpm/cygwin-files.req.list

%changelog
* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 151-alt1
- initial build for Sisyphus.

