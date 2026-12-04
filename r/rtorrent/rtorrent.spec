%define _unpackaged_files_terminate_build 1

Name: rtorrent
Version: 0.16.29
Release: alt1

Summary: rTorrent - rakshasa's ncurses BitTorrent client using librTorrent
Group: Networking/File transfer
License: GPL-2.0-or-later AND LGPL-2.0-or-later AND MPL-1.0
Url: https://github.com/rakshasa/rtorrent/wiki

# https://github.com/rakshasa/rtorrent.git
Source: %name-%version.tar

BuildRequires: gcc-c++ libcurl-devel libncursesw-devel libssl-devel libstdc++-devel libtinfo-devel zlib-devel
BuildRequires: cppunit-devel
BuildRequires: libxmlrpc-devel >= 0.12.2 tinyxml-devel
BuildRequires: libtorrent-devel = %version, liblua-devel

%description
rTorrent is a ncurses based client and is therefor ideal to use with
screen. rTorrent features:

* Use an URL or file path to add torrents at runtime.
* Emacs'ish find-file support for opening torrents.
* Stop/delete/resume torrents.
* Optionally loads/saves/deletes torrents automatically in a session
  directory.
* Safe fast resume support.
* Shows lots of information about peers and the torrent.
* Only one torrent at a time is checked.

%package lua
Summary: Lua bindings for %name
Group: Development/Other
Requires: %name = %EVR
BuildArch: noarch

%description lua
Lua bindings for %name

%prep
%setup
mv -f COPYING COPYING.orig
ln -s $(relative %_licensedir/GPL-2 %_docdir/%name/COPYING) COPYING

%build
%autoreconf
%configure --with-xmlrpc-c
%make_build

%install
%makeinstall_std

%files
%doc AUTHORS doc/rtorrent.rc doc/rtorrent.rc-example doc/manual
%_bindir/%name
%dir %_datadir/%name

%files lua
%doc doc/rtorrent.rc.lua-example
%_datadir/%name/lua

%changelog
* Fri Dec 04 2026 L.A. Kostis <lakostis@altlinux.ru> 0.16.29-alt1
- 0.16.29.

* Tue Sep 08 2026 L.A. Kostis <lakostis@altlinux.ru> 0.16.22-alt1
- 0.16.22.

* Mon Jul 27 2026 L.A. Kostis <lakostis@altlinux.ru> 0.16.18-alt1
- 0.16.18.

* Sun May 24 2026 L.A. Kostis <lakostis@altlinux.ru> 0.16.12-alt1
- 0.16.12.

* Fri Jan 23 2026 L.A. Kostis <lakostis@altlinux.ru> 0.16.6-alt1
- 0.16.6.
- License: use SPDX tags and cover under
  GPL/MPL/LGPL (due libtorrent).

* Thu Dec 11 2025 L.A. Kostis <lakostis@altlinux.ru> 0.16.5-alt1
- 0.16.5.

* Mon Nov 17 2025 L.A. Kostis <lakostis@altlinux.ru> 0.16.2-alt1
- 0.16.2.
- BR: simplify according upstream.
- libxml->tinyxml.
- Added lua bindings.

* Tue Sep 02 2025 L.A. Kostis <lakostis@altlinux.ru> 0.15.6-alt1
- 0.15.6.

* Sat Jun 28 2025 L.A. Kostis <lakostis@altlinux.ru> 0.15.5-alt1
- 0.15.5.

* Thu Jun 19 2025 L.A. Kostis <lakostis@altlinux.ru> 0.15.4-alt1
- 0.15.4.

* Fri May 30 2025 L.A. Kostis <lakostis@altlinux.ru> 0.15.3-alt1
- 0.15.3.

* Sat Apr 19 2025 L.A. Kostis <lakostis@altlinux.ru> 0.15.2-alt1
- 0.15.2.
- rpc_manager: fix UB.

* Thu Feb 20 2025 L.A. Kostis <lakostis@altlinux.ru> 0.15.1-alt1
- 0.15.1.

* Wed Oct 16 2024 L.A. Kostis <lakostis@altlinux.ru> 0.10.0-alt1
- 0.10.0.
- Remove merged patches.

* Wed Feb 14 2024 L.A. Kostis <lakostis@altlinux.ru> 0.9.8-alt2
- Fix buffer overflow (upstream MR#1169).

* Wed Jan 24 2024 Grigory Ustinov <grenka@altlinux.org> 0.9.8-alt1.1
- NMU: fixed FTBFS.

* Fri Jun 05 2020 Aleksei Nikiforov <darktemplar@altlinux.org> 0.9.8-alt1
- Updated to upstream version 0.9.8.

* Wed Sep 26 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 0.9.7-alt1
- Updated to upstream version 0.9.7.

* Mon Sep 11 2017 Aleksei Nikiforov <darktemplar@altlinux.org> 0.9.6-alt2
- Fixed build with new cppunit.

* Sat Nov 07 2015 Afanasov Dmitry <ender@altlinux.org> 0.9.6-alt1
- 0.9.6

* Tue Mar 11 2014 Denis Smirnov <mithraen@altlinux.ru> 0.9.3-alt1
- 0.9.3

* Wed Apr 10 2013 Denis Smirnov <mithraen@altlinux.ru> 0.9.2-alt1
- 0.9.2

* Mon Jul 16 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.8.7-alt1.1
- Fixed build

* Sat Nov 13 2010 Alexey Morsov <swi@altlinux.ru> 0.8.7-alt1
- new version
- clean spec-file
- put man back (patch)

* Fri Jan 15 2010 Alexey Morsov <swi@altlinux.ru> 0.8.6-alt1
- new version

* Tue Aug 04 2009 Alexey Morsov <swi@altlinux.ru> 0.8.5-alt2
- remove unnecessary doc files (bug #19029)

* Wed Jul 15 2009 Alexey Morsov <swi@altlinux.ru> 0.8.5-alt1
- new version

* Mon May 11 2009 Alexey Morsov <swi@altlinux.ru> 0.8.4-alt2
- fix build with gcc4.4

* Wed Nov 26 2008 Alexey Morsov <swi@altlinux.ru> 0.8.4-alt1
- new version

* Thu Nov 06 2008 Alexey Morsov <swi@altlinux.ru> 0.8.3-alt1
- new version

* Fri Jul 25 2008 Alexey Morsov <swi@altlinux.ru> 0.8.2-alt3
[ Alexey Morsov ]
- spec fix
  + change librtorrent to libtorrent

* Sat May 31 2008 Alexey Morsov <swi@altlinux.ru> 0.8.2-alt2
- fix BuildRequires for libxmlrpc

* Tue May 20 2008 Alexey Morsov <swi@altlinux.ru> 0.8.2-alt1
- new version
- enable scgi support (#15686)

* Wed Jan 30 2008 Alexey Morsov <swi@altlinux.ru> 0.8.0-alt1
- version 0.8.0
- new with DHT support

* Tue Dec 11 2007 Alexey Morsov <swi@altlinux.ru> 0.7.9-alt1
- version 0.7.9

* Sun Oct 14 2007 Alexey Morsov <swi@altlinux.ru> 0.7.8-alt1
- version 0.7.8
- Added Peer Exchange support, enable with the "peer_exchange=yes" 
option.
- Fixed the wrong tracker requests being sent when finishing a torrent.
- Renamed all commands to from e.g "get_d_*" to "d.get_*". Remember to 
update your rc file.
- Improved XMLRPC support, including support for 64bit ints, removed 
defective FastCGI support

* Tue Aug 07 2007 Alexey Morsov <swi@altlinux.ru> 0.7.5-alt1
- version 0.7.5
- now compile over libncursesw (thanks to thresh)
- Fixed a bug that caused piped requests to be lost.
- The old option handler has been rewritten.

* Tue Aug 07 2007 Pavlov Konstantin <thresh@altlinux.ru> 0.7.4-alt1.1
- Build with libncursesw-devel.

* Mon Apr 09 2007 Alexey Morsov <swi@altlinux.ru> 0.7.4-alt1
- new version
- remove patch (now use subst)
- fix spec and buildrequires

* Mon Feb 12 2007 Alexey Morsov <swi@altlinux.ru> 0.6.4-alt3
- add libgssapi-devel (new libcurl?)

* Tue Jan 09 2007 Alexey Morsov <swi@altlinux.ru> 0.6.4-alt2
- fix for librtorrent (rename libtorrent)

* Mon Nov 13 2006 Andrei Bulava <abulava@altlinux.ru> 0.6.4-alt1
- 0.6.4
- built with "-Os" instead of "-O2" as suggested by upstream
  (thanks to reporters of #10248 for pointing at random segfaults)

* Mon Sep 11 2006 Andrei Bulava <abulava@altlinux.ru> 0.5.3-alt1
- 0.5.3

* Thu May 04 2006 Andrei Bulava <abulava@altlinux.ru> 0.4.5-alt1
- 0.4.5
- replaced COPYING with a symlink to the system-wide GPL-2 text

* Fri Nov 18 2005 Andrei Bulava <abulava@altlinux.ru> 0.3.6-alt1
- 0.3.6

* Fri Oct 28 2005 Andrei Bulava <abulava@altlinux.ru> 0.3.5-alt1
- 0.3.5

* Mon Sep 26 2005 Andrei Bulava <abulava@altlinux.ru> 0.3.0-alt1
- 0.3.0
- minor spec fixes regarding build process

* Mon Jun 13 2005 Andrei Bulava <abulava@altlinux.ru> 0.2.4-alt1
- initial build for ALT Linux
