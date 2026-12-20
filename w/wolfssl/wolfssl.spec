%define sover 47

Name: wolfssl
Version: 5.9.6
Release: alt1

Summary: Embedded SSL/TLS Library
License: GPL-3.0
Group: System/Libraries

Url: https://www.%name.com/
Vcs: https://github.com/wolfSSL/%name
Packager: Nazarov Denis <nenderus@altlinux.org>

# https://github.com/wolfSSL/%name/archive/v%version-stable/%name-%version-stable.tar.gz
Source: %name-%version-stable.tar

%description
The wolfSSL embedded SSL library is a lightweight SSL/TLS library written in ANSI C and targeted for embedded, RTOS, and resource-constrained environments - primarily because of its small size, speed, and feature set.  It is commonly used in standard operating environments as well because of its royalty-free pricing and excellent cross platform support.  wolfSSL supports industry standards up to the current TLS 1.3 and DTLS 1.2 levels, is up to 20 times smaller than OpenSSL, and offers progressive ciphers such as ChaCha20, Curve25519, NTRU, and Blake2b.  User benchmarking and feedback reports dramatically better performance when using wolfSSL over OpenSSL.

%package -n lib%name%sover
Summary: Embedded SSL/TLS Library
Group: System/Libraries

%description -n lib%name%sover
The wolfSSL embedded SSL library is a lightweight SSL/TLS library written in ANSI C and targeted for embedded, RTOS, and resource-constrained environments - primarily because of its small size, speed, and feature set.  It is commonly used in standard operating environments as well because of its royalty-free pricing and excellent cross platform support.  wolfSSL supports industry standards up to the current TLS 1.3 and DTLS 1.2 levels, is up to 20 times smaller than OpenSSL, and offers progressive ciphers such as ChaCha20, Curve25519, NTRU, and Blake2b.  User benchmarking and feedback reports dramatically better performance when using wolfSSL over OpenSSL.

%package -n lib%name-devel
Summary: Header files and development libraries for %name
Group: Development/C

%description -n lib%name-devel
This package contains the header files and development libraries for %name.

%prep
%setup -n %name-%version-stable

%build
%autoreconf
%configure \
	--enable-distro \
	--enable-jni \
	--enable-writedup \
	--disable-option-checking
%make_build

%install
%makeinstall_std
%__install -m0644 %name/options.h %buildroot%_includedir/%name
%__rm -f %buildroot%_libdir/lib%name.a

%files -n lib%name%sover
%_libdir/lib%name.so.%sover
%_libdir/lib%name.so.*

%files -n lib%name-devel
%_bindir/%name-config
%dir %_libdir/cmake/%name
%_libdir/cmake/%name/*.cmake
%dir %_defaultdocdir/%name
%_defaultdocdir/%name/*
%dir %_includedir/%name
%_includedir/%name/*
%_libdir/lib%name.so
%_pkgconfigdir/%name.pc

%changelog
* Sun Dec 20 2026 Nazarov Denis <nenderus@altlinux.org> 5.9.6-alt1
- New version 5.9.6.
- New soname 47.

* Sun Sep 27 2026 Nazarov Denis <nenderus@altlinux.org> 5.9.4-alt1
- New version 5.9.4.

* Sat Sep 19 2026 Nazarov Denis <nenderus@altlinux.org> 5.9.2-alt1
- New version 5.9.2.

* Tue Apr 14 2026 Nazarov Denis <nenderus@altlinux.org> 5.9.1-alt1
- New version 5.9.1.

* Sat Mar 21 2026 Nazarov Denis <nenderus@altlinux.org> 5.9.0-alt1
- New version 5.9.0.

* Sat Nov 22 2025 Nazarov Denis <nenderus@altlinux.org> 5.8.4-alt1
- New version 5.8.4.

* Thu Aug 07 2025 Nazarov Denis <nenderus@altlinux.org> 5.8.2-alt2
- Include options.h into devel subpackage (ALT #55533)
- Enable JNI support (ALT #55534)

* Sat Jul 19 2025 Nazarov Denis <nenderus@altlinux.org> 5.8.2-alt1
- New version 5.8.2.

* Sat Apr 26 2025 Nazarov Denis <nenderus@altlinux.org> 5.8.0-alt1
- New version 5.8.0.

* Fri Jan 03 2025 Nazarov Denis <nenderus@altlinux.org> 5.7.6-alt1
- New version 5.7.6.

* Sat Oct 26 2024 Nazarov Denis <nenderus@altlinux.org> 5.7.4-alt1
- New version 5.7.4.

* Tue Mar 26 2024 Nazarov Denis <nenderus@altlinux.org> 5.7.0-alt1
- New version 5.7.0.

* Wed Dec 20 2023 Nazarov Denis <nenderus@altlinux.org> 5.6.6-alt1
- New version 5.6.6.

* Tue Nov 07 2023 Nazarov Denis <nenderus@altlinux.org> 5.6.4-alt1
- New version 5.6.4.

* Wed Jun 21 2023 Nazarov Denis <nenderus@altlinux.org> 5.6.3-alt1
- New version 5.6.3.

* Sat Jun 10 2023 Nazarov Denis <nenderus@altlinux.org> 5.6.2-alt1
- New version 5.6.2.

* Sat Mar 25 2023 Nazarov Denis <nenderus@altlinux.org> 5.6.0-alt1
- Version 5.6.0

* Thu Dec 22 2022 Nazarov Denis <nenderus@altlinux.org> 5.5.4-alt1
- Version 5.5.4

* Sun Nov 06 2022 Nazarov Denis <nenderus@altlinux.org> 5.5.3-alt1
- Version 5.5.3

* Sat Oct 29 2022 Nazarov Denis <nenderus@altlinux.org> 5.5.2-alt1
- Version 5.5.2

* Wed Sep 28 2022 Nazarov Denis <nenderus@altlinux.org> 5.5.1-alt1
- Version 5.5.1

* Wed Aug 31 2022 Nazarov Denis <nenderus@altlinux.org> 5.5.0-alt1
- Version 5.5.0

* Wed Jul 13 2022 Nazarov Denis <nenderus@altlinux.org> 5.4.0-alt1
- Version 5.4.0

* Wed May 04 2022 Nazarov Denis <nenderus@altlinux.org> 5.3.0-alt1
- Version 5.3.0

* Mon Feb 21 2022 Nazarov Denis <nenderus@altlinux.org> 5.2.0-alt1
- Version 5.2.0

* Mon Jan 03 2022 Nazarov Denis <nenderus@altlinux.org> 5.1.1-alt1
- Version 5.1.1

* Tue Dec 28 2021 Nazarov Denis <nenderus@altlinux.org> 5.1.0-alt1
- Version 5.1.0

* Tue Nov 02 2021 Nazarov Denis <nenderus@altlinux.org> 5.0.0-alt1
- Version 5.0.0

* Mon Nov 01 2021 Nazarov Denis <nenderus@altlinux.org> 4.8.1-alt2
- Enable write duplication for compatibility with RPCS3

* Mon Jul 26 2021 Nazarov Denis <nenderus@altlinux.org> 4.8.1-alt1
- Version 4.8.1

* Tue Jul 13 2021 Nazarov Denis <nenderus@altlinux.org> 4.8.0-alt1
- Version 4.8.0

* Thu Jul 08 2021 Nazarov Denis <nenderus@altlinux.org> 4.7.0-alt2
- Build with configure

* Tue Feb 16 2021 Nazarov Denis <nenderus@altlinux.org> 4.7.0-alt1
- Version 4.7.0

* Thu Feb 04 2021 Nazarov Denis <nenderus@altlinux.org> 4.6.0-alt2
- Build with cmake

* Wed Feb 03 2021 Nazarov Denis <nenderus@altlinux.org> 4.6.0-alt1
- Version 4.6.0

* Fri Nov 06 2020 Nazarov Denis <nenderus@altlinux.org> 4.5.0-alt1
- Initial build for ALT Linux
