Name: simdutf
Version: 9.6.0
Release: alt1

Summary: SIMD assisted Unicode validation and transcoding
License: MIT or Apache-2.0
Group: Development/C++
URL: https://simdutf.github.io/simdutf
VCS: https://github.com/simdutf/simdutf

Source: %name-%version.tar

BuildRequires(pre): rpm-build-cmake
BuildRequires: gcc-c++
BuildRequires: ctest

%package -n libsimdutf40
Summary: SIMD assisted Unicode validation and transcoding
Group: Development/C++

%package -n libsimdutf-devel
Summary: SIMD assisted Unicode validation and transcoding
Group: Development/C++

%define desc\
Unicode routines (UTF8, UTF16, UTF32) and Base64: billions of characters\
per second using SSE2, AVX2, NEON, AVX-512, RISC-V Vector Extension.\
Part of Node.js, WebKit/Safari and Bun.

%description %desc

%description -n libsimdutf40 %desc
This package provides simdutf shared library.

%description -n libsimdutf-devel %desc
This package contains simdutf development part.

%prep
%setup

%build
%cmake	-DBUILD_SHARED_LIBS=ON \
	-DSIMDUTF_CXX_STANDARD=20 \
	-DSIMDUTF_BENCHMARKS=OFF \
	-DSIMDUTF_TOOLS=OFF
%cmake_build

%install
%cmake_install

%check
%ctest

%files -n libsimdutf40
%doc AUTHORS CONTRIBUTORS LICENSE*
%_libdir/libsimdutf.so.*

%files -n libsimdutf-devel
%doc AUTHORS CONTRIBUTORS LICENSE* *.md
%_includedir/simdutf.h
%_includedir/simdutf_c.h
%_includedir/simdutf
%_libdir/cmake/simdutf
%_libdir/pkgconfig/simdutf.pc
%_libdir/libsimdutf.so

%changelog
* Mon Dec 21 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 9.6.0-alt1
- 9.6.0 released

* Tue Dec 01 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 9.5.1-alt1
- 9.5.1 released

* Wed Nov 25 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 9.5.0-alt1
- 9.5.0 released

* Mon Nov 16 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 9.4.0-alt1
- 9.4.0 released

* Fri Oct 30 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 9.3.3-alt1
- 9.3.3 released

* Fri Oct 23 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 9.3.2-alt1
- 9.3.2 released

* Tue Sep 15 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 9.1.2-alt1
- 9.1.2 released

* Wed Sep 09 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 9.1.1-alt1
- 9.1.1 released

* Wed Apr 29 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 9.0.0-alt1
- 9.0.0 released

* Wed Feb 18 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 8.0.0-alt1
- 8.0.0 released

* Wed Nov 19 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 7.6.0-alt1
- 7.6.0 released

* Tue Oct 21 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 7.5.0-alt1
- 7.5.0 released

* Tue Sep 16 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 7.4.0-alt1
- 7.4.0 released

* Mon Jun 02 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 7.3.0-alt1
- 7.3.0 released

* Wed May 28 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 7.0.0-alt1
- 7.0.0 released

* Wed Apr 30 2025 Ilya Sorochan <k0tran@altlinux.org> 6.5.0-alt1
- 5.5.0 -> 6.5.0 (libsimdutf10 -> libsimdutf20)

* Fri Oct 04 2024 Ilya Sorochan <k0tran@altlinux.org> 5.5.0-alt1
- Initial build.
