Name: live555
Version: 20261223
Release: alt1

Summary: Live555.com Streaming Media Library Utilities
License: LGPLv3
Group: System/Libraries
URL: https://download.live555.com/

Source: %name-%version-%release.tar

BuildRequires: gcc-c++ libssl-devel

%package -n lib%name
Summary: Live555.com Streaming Media Library
Group: System/Libraries

%package -n lib%name-devel
Summary: Development files of the Live555.com Streaming Media Library
Group: Development/C++
Provides: liblive-devel = %version-%release
Obsoletes: liblive-devel < %version-%release

%description
This code forms a set of C++ libraries for multimedia streaming, using
open standard protocols (RTP/RTCP, RTSP, SIP). These libraries - which
can be compiled for Unix (including Linux and Mac OS X), Windows, and
QNX (and other POSIX-compliant systems) - can be used to build
streaming applications.

This package contains the example apps of live555.com.

%description -n lib%name
This code forms a set of C++ libraries for multimedia streaming, using
open standard protocols (RTP/RTCP, RTSP, SIP). These libraries - which
can be compiled for Unix (including Linux and Mac OS X), Windows, and
QNX (and other POSIX-compliant systems) - can be used to build
streaming applications.

This package contains live555 libraries.

%description -n lib%name-devel
This code forms a set of C++ libraries for multimedia streaming, using
open standard protocols (RTP/RTCP, RTSP, SIP). These libraries - which
can be compiled for Unix (including Linux and Mac OS X), Windows, and
QNX (and other POSIX-compliant systems) - can be used to build
streaming applications.

This package contains all needed files to build programs based on live555.com.

%prep
%setup

%build
sh genMakefiles linux
%make_build CPPFLAGS='%optflags %optflags_shared -DNO_STD_LIB'

%install
%makeinstall_std PREFIX=%prefix LIBDIR=%_libdir
cat > live555.pc << 'E_O_F'
prefix=%_prefix
exec_prefix=%_prefix
libdir=%_libdir
includedir=%_includedir

Name: live555
Description: Live555.com Streaming Media Library
Version: %version
Libs: -lliveMedia
Cflags: -I${includedir}/liveMedia -I${includedir}/UsageEnvironment -I${includedir}/groupsock -I${includedir}/BasicUsageEnvironment
E_O_F
install -pm0644 -D live555.pc %buildroot%_pkgconfigdir/live555.pc
rm -v %buildroot%_libdir/*.a
for f in BasicUsageEnvironment UsageEnvironment groupsock; do
echo 'INPUT(AS_NEEDED(%_libdir/libliveMedia.so))' >%buildroot%_libdir/lib$f.so
done

%files
%doc COPYING README
%_bindir/*

%files -n lib%name
%_libdir/libliveMedia.so.*

%files -n lib%name-devel
%_libdir/lib*.so
%_includedir/BasicUsageEnvironment
%_includedir/UsageEnvironment
%_includedir/groupsock
%_includedir/liveMedia
%_pkgconfigdir/live555.pc

%changelog
* Thu Dec 24 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261223-alt1
- 2026.12.23 released

* Mon Dec 21 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261221-alt1
- 2026.12.21 released

* Wed Dec 09 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261208-alt1
- 2026.12.08 released

* Mon Dec 07 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261204-alt1
- 2026.12.04 released

* Wed Dec 02 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261201-alt1
- 2026.12.01 released

* Mon Nov 30 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261129-alt1
- 2026.11.29 released

* Mon Nov 23 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261122-alt1
- 2026.11.22 released

* Mon Nov 09 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261108-alt1
- 2026.11.08 released

* Thu Nov 05 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261105-alt1
- 2026.11.05 released

* Mon Nov 02 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261029-alt1
- 2026.10.29 released

* Tue Oct 27 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261024-alt1
- 2026.10.24 released

* Fri Oct 23 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261023-alt1
- 2026.10.23 released

* Thu Jul 30 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20260723-alt1
- 2026.07.23 released

* Mon Dec 01 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 20251106-alt1
- 2025.11.06 released

* Fri Oct 13 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20230724-alt2
- add pkgconfig file

* Fri Oct 06 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20230724-alt1
- 2023.07.24 released

* Fri Nov 25 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 20221119-alt1
- 2022.11.19 released

* Wed Oct 27 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 20211020-alt1
- 2021.10.20 released

* Mon Aug 30 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 20201201-alt2
- unpackaged static libraries dropped

* Tue Dec 01 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 20201201-alt1
- 2020.12.01 released

* Wed Jan 24 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 20140725-alt2
- Fixed build with new glibc.

* Sat Jun 06 2015 Sergey Bolshakov <sbolshakov@altlinux.ru> 20140725-alt1
- 20140725 snapshot

* Wed Dec 10 2014 Sergey Bolshakov <sbolshakov@altlinux.ru> 20140527-alt1
- 20140527 snapshot

* Tue Oct 16 2012 Sergey Bolshakov <sbolshakov@altlinux.ru> 20120913-alt1
- 20120913 snapshot

* Wed Jan 25 2012 Sergey Bolshakov <sbolshakov@altlinux.ru> 20120125-alt1
- 20120125 snapshot

* Fri Dec 16 2011 Sergey Bolshakov <sbolshakov@altlinux.ru> 20111202-alt1
- 20111202 snapshot

* Tue Nov 15 2011 Sergey Bolshakov <sbolshakov@altlinux.ru> 20111108-alt1
- 20111108 snapshot

* Wed Oct 19 2011 Sergey Bolshakov <sbolshakov@altlinux.ru> 20111018-alt1
- 20111118 snapshot

* Mon Nov 01 2010 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.0.0-alt0.2009.04.20.1
- Rebuilt for soname set-versions

* Tue May 12 2009 Pavlov Konstantin <thresh@altlinux.ru> 0.0.0-alt0.2009.04.20
- 2009.04.20 version.
- Introduced shared library (thanks Fedora and Debian folks for patches).

* Thu Aug 14 2008 Pavlov Konstantin <thresh@altlinux.ru> 0.0.0-alt0.2008.07.25
- 2008.07.25 version.

* Tue Nov 06 2007 Pavlov Konstantin <thresh@altlinux.ru> 0.0.0-alt0.2007.11.01
- 2007.11.01 version.

* Wed Aug 22 2007 Pavlov Konstantin <thresh@altlinux.ru> 0.0.0-alt0.2007.08.03a
- 2007.08.03a version.

* Wed Jun 27 2007 Pavlov Konstantin <thresh@altlinux.ru> 0.0.0-alt0.2007.05.24
- 2007.05.24 version.

* Wed May 02 2007 Pavlov Konstantin <thresh@altlinux.ru> 0.0.0-alt0.2007.04.24a
- 2007.04.24a version.

* Sun Mar 04 2007 Pavlov Konstantin <thresh@altlinux.ru> 0.0.0-alt0.2007.02.20
- 2007.02.20 version.

* Thu Sep 07 2006 Pavlov Konstantin <thresh@altlinux.ru> 0.0.0-alt0.2006.09.07
- 2006.09.07 version.

* Sun Aug 13 2006 Pavlov Konstantin <thresh@altlinux.ru> 0.0.0-alt0.2006.08.07
- 2006.08.07 version.
- Renamed to live555.

* Mon Jul 17 2006 Pavlov Konstantin <thresh@altlinux.ru> 0.0.0-alt0.2006.07.04
- 2006.07.04 version.

* Fri Jun 02 2006 Pavlov Konstantin <thresh@altlinux.ru> 0.0.0-alt0.2006.05.17
- 2006.05.17 version.

* Tue May 16 2006 Pavlov Konstantin <thresh@altlinux.ru> 0.0.0-alt0.2006.05.15
- 2006.05.15 version.

* Sat Dec 10 2005 Pavlov Konstantin <thresh@altlinux.ru> 0.0.0-alt0.2005.12.09
- Initial build for ALT Linux.
- specfile is based on Mandriva's spec.

