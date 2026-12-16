Name: bindfs
Version: 1.18.4
Release: alt2
License: GPLv2

Summary: %name is a FUSE filesystem for mounting a directory to another location, similarly to mount --bind

Group: System/Base
URL: https://github.com/mpartel/bindfs
# Source-url: https://github.com/mpartel/bindfs/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar
Source1: mount.fuse.bindfs

BuildRequires: libfuse3-devel
Requires: /usr/bin/fusermount3

%description
bindfs is a FUSE filesystem for mounting a directory to another
location, similarly to mount --bind.
The permissions inside the mountpoint can be altered using various
rules.

%prep
%setup

%build
%autoreconf
%configure \
	--enable-static=no \
	--with-fuse3
%make

%install
%makeinstall_std
install -Dpm755 %SOURCE1 %buildroot%_sbindir/mount.fuse.bindfs

%files
%doc COPYING ChangeLog README.md TODO
%_bindir/*
%_sbindir/mount.fuse.bindfs
%_man1dir/*

%changelog
* Wed Dec 16 2026 Vitaly Lipatov <lav@altlinux.ru> 1.18.4-alt2
- Replace BuildRequires: libfuse-devel with libfuse3-devel; add fstab helper.

* Fri Nov 27 2026 Vitaly Lipatov <lav@altlinux.ru> 1.18.4-alt1
- New version 1.18.4

* Fri Mar 12 2021 Slava Aseev <ptrnine@altlinux.org> 1.15.1-alt1
- Updated to upstream version 1.15.1

* Mon Sep 03 2018 Pavel Moseev <mars@altlinux.org> 1.13.9-alt1
- Updated to upstream version 1.13.9

* Thu Sep 04 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 1.12.6-alt1
- Version 1.12.6

* Sat May 11 2013 Slava Dubrovskiy <dubrsl@altlinux.org> 1.12.1-alt1
- New version

* Sat Nov 17 2012 Slava Dubrovskiy <dubrsl@altlinux.org> 1.11-alt1
- New version

* Tue Nov 15 2011 Slava Dubrovskiy <dubrsl@altlinux.org> 1.9-alt1
- Build for ALT
