Name: bitcoin
Version: 32.2
Release: alt1

Summary: peer-to-peer network based anonymous digital currency
License: MIT
Group: Networking/Other

Url: http://www.bitcoin.org/
Source: %name-%version.tar
Patch0: %name-%version-%release.patch

BuildRequires: boost-filesystem-devel boost-interprocess-devel boost-program_options-devel boost-signals-devel boost-asio-devel
BuildRequires: gcc-c++ libevent-devel libprotobuf-devel libqrencode-devel libsqlite3-devel
BuildRequires: libssl-devel protobuf-compiler python3-dev qt6-base-devel qt6-tools-devel capnproto-devel
BuildRequires: cmake

%description
Q. What is Bitcoin?
A. Bitcoin is a peer-to-peer currency. Peer-to-peer means that no
central authority issues new money or tracks transactions. These tasks
are managed collectively by the network.

Q. How does Bitcoin work?
A. Bitcoin utilises public-key cryptography. A coin contains the owner's
public key. When a coin is transferred from user A to user B, A adds B's
public key to the coin, and the coin is signed using A's private key. B
now owns the coin and can transfer it further. A is prevented from
transferring the already spent coin to other users because a public list
of all previous transactions is collectively maintained by the network.
Before each transaction the coin's validity will be checked.

%prep
%setup
%patch0 -p1

%build
%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}

%cmake \
	-DBUILD_GUI=ON \
	-DBUILD_DAEMON=ON \
	-DBUILD_CLI=ON \
	-DBUILD_TESTS=OFF \
	-DWITH_BDB=OFF

%cmake_build

%install
%cmake_install

%pre
rm -f %_bindir/%name

%files
%_bindir/%{name}*
/usr/libexec/*
%_mandir/man1/bitcoin*.1.*
%doc doc/*

%changelog
* Mon Dec 21 2026 Alexei Takaseev <taf@altlinux.org> 32.2-alt1
- 32.2 (Fixes: CVE-2026-117346, CVE-2026-117349, CVE-2026-117350)

* Tue Oct 27 2026 Alexei Takaseev <taf@altlinux.org> 32.1-alt1
- 32.1

* Thu Oct 22 2026 Alexei Takaseev <taf@altlinux.org> 32.0-alt1
- 32.0

* Tue Jul 07 2026 Alexei Takaseev <taf@altlinux.org> 31.1-alt1
- 31.1

* Thu Apr 16 2026 Alexei Takaseev <taf@altlinux.org> 31.0-alt1
- 31.0

* Sun Jan 11 2026 Alexei Takaseev <taf@altlinux.org> 30.2-alt1
- 30.2

* Fri Dec 19 2025 Alexei Takaseev <taf@altlinux.org> 30.1-alt1
- 30.1

* Thu Oct 16 2025 Alexei Takaseev <taf@altlinux.org> 30.0-alt1
- 30.0

* Tue Sep 09 2025 Alexei Takaseev <taf@altlinux.org> 29.1-alt1
- 29.1

* Sat Apr 12 2025 Alexei Takaseev <taf@altlinux.org> 29.0-alt1
- 29.0
- Use cmake for build
- Add BR libsqlite3-devel and qt5-tools-devel
- Disable build tests

* Wed Jan 08 2025 Alexei Takaseev <taf@altlinux.org> 28.1-alt1
- 28.1

* Mon Dec 23 2024 Alexei Takaseev <taf@altlinux.org> 28.0-alt2
- Build with libdb-6.1

* Mon Dec 16 2024 Alexei Takaseev <taf@altlinux.org> 28.0-alt1
- 28.0

* Tue Nov 05 2024 Alexei Takaseev <taf@altlinux.org> 27.2-alt1
- 27.2

* Thu Aug 01 2024 Alexei Takaseev <taf@altlinux.org> 27.1-alt1
- 27.1

* Tue Apr 16 2024 Alexei Takaseev <taf@altlinux.org> 27.0-alt1
- 27.0

* Tue Mar 26 2024 Alexei Takaseev <taf@altlinux.org> 26.1-alt1
- 26.1

* Wed Oct 18 2023 Alexei Takaseev <taf@altlinux.org> 25.1-alt1
- 25.1

* Fri May 26 2023 Alexei Takaseev <taf@altlinux.org> 25.0-alt1
- 25.0

* Wed Dec 07 2022 Alexei Takaseev <taf@altlinux.org> 24.0.1-alt1
- 24.0.1

* Fri Nov 18 2022 Alexei Takaseev <taf@altlinux.org> 24.0-alt1
- 24.0

* Fri Apr 22 2022 Alexei Takaseev <taf@altlinux.org> 23.0-alt1
- 23.0

* Thu Sep 09 2021 Alexei Takaseev <taf@altlinux.org> 22.0-alt1
- 22.0

* Wed Aug 25 2021 Alexei Takaseev <taf@altlinux.org> 0.21.1-alt4
- Added -ffat-lto-objects to %optflags_lto.

* Thu Aug 19 2021 Aleksei Nikiforov <darktemplar@altlinux.org> 0.21.1-alt3
- Rebuilt with boost-1.77.0.

* Mon Aug 02 2021 Alexei Takaseev <taf@altlinux.org> 0.21.1-alt2
- Build with python3

* Fri Apr 30 2021 Alexei Takaseev <taf@altlinux.org> 0.21.1-alt1
- 0.21.1

* Thu Jan 14 2021 Alexei Takaseev <taf@altlinux.org> 0.21.0-alt1
- 0.21.0

* Mon Aug 03 2020 Alexei Takaseev <taf@altlinux.org> 0.20.1-alt1
- 0.20.1

* Wed Jun 03 2020 Alexei Takaseev <taf@altlinux.org> 0.20.0-alt1
- 0.20.0

* Thu Mar 05 2020 Alexei Takaseev <taf@altlinux.org> 0.19.1-alt1
- 0.19.1

* Tue Feb 04 2020 Alexei Takaseev <taf@altlinux.org> 0.19.1-alt0.rc1
- 0.19.1rc1
- Fix build with boost-1.72

* Tue Nov 19 2019 Alexei Takaseev <taf@altlinux.org> 0.19.0.1-alt1
- Version 0.19.0.1

* Mon Nov 11 2019 Alexei Takaseev <taf@altlinux.org> 0.19.0-alt1
- Version 0.19.0

* Mon Oct 28 2019 Alexei Takaseev <taf@altlinux.org> 0.18.1-alt2
- Remove BR: lcov

* Sun Aug 04 2019 Alexei Takaseev <taf@altlinux.org> 0.18.1-alt1
- Version 0.18.1

* Fri May 03 2019 Alexei Takaseev <taf@altlinux.org> 0.18.0-alt1
- Version 0.18.0

* Mon Dec 24 2018 Alexei Takaseev <taf@altlinux.org> 0.17.1-alt1
- Version 0.17.1

* Tue Oct 30 2018 Alexei Takaseev <taf@altlinux.org> 0.17.0.1-alt1
- Version 0.17.0.1

* Tue Oct 02 2018 Alexei Takaseev <taf@altlinux.org> 0.17.0-alt1
- Version 0.17.0

* Tue Sep 18 2018 Alexei Takaseev <taf@altlinux.org> 0.16.3-alt1
- Version 0.16.3

* Wed Aug 29 2018 Grigory Ustinov <grenka@altlinux.org> 0.16.2-alt1.1
- NMU: Rebuild with new openssl 1.1.0.

* Fri Jul 27 2018 Alexei Takaseev <taf@altlinux.org> 0.16.2-alt1
- Version 0.16.2

* Thu Jun 14 2018 Alexei Takaseev <taf@altlinux.org> 0.16.1-alt1
- Version 0.16.1

* Thu May 31 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 0.16.0-alt2.1
- NMU: rebuilt with boost-1.67.0

* Thu Apr 19 2018 Alexei Takaseev <taf@altlinux.org> 0.16.0-alt2
- Rebuild with boost 1.66.0

* Mon Feb 26 2018 Alexei Takaseev <taf@altlinux.org> 0.16.0-alt1
- Version 0.16.0

* Fri Nov 10 2017 Alexei Takaseev <taf@altlinux.org> 0.15.1-alt1
- Version 0.15.1

* Thu Sep 21 2017 Alexei Takaseev <taf@altlinux.org> 0.15.0.1-alt1
- Version 0.15.0.1

* Thu Sep 14 2017 Alexei Takaseev <taf@altlinux.org> 0.15.0-alt1
- Version 0.15.0

* Wed Jun 10 2015 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.9.3-alt1.rc1.1.1
- Rebuilt with:
 + gcc5 C++11 ABI.
 + boost 1.58.0.

* Sat Jan 03 2015 Ivan A. Melnikov <iv@altlinux.org> 0.9.3-alt1.rc1.1
- rebuild with boost 1.57.0

* Thu Sep 04 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.9.3-alt1.rc1
- Version 0.9.3rc1

* Fri Apr 19 2013 Dmitry V. Levin (QA) <qa_ldv@altlinux.org> 0.6.0-alt1.4.qa1
- NMU: rebuilt for updated dependencies.

* Sun Feb 10 2013 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.6.0-alt1.4
- Rebuilt with Boost 1.53.0

* Thu Nov 29 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.6.0-alt1.3
- Rebuilt with Boost 1.52.0

* Thu Sep 06 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.6.0-alt1.2
- Rebuilt with Boost 1.51.0
- Enabled debuginfo

* Thu Apr 05 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.6.0-alt1.1
- Rebuilt with Boost 1.49.0

* Sat Mar 31 2012 Vladimir V. Kamarzin <vvk@altlinux.org> 0.6.0-alt1
- 0.6.0 (Closes: #26403).

* Sun Dec 04 2011 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.4.0-alt1.1
- Rebuilt with Boost 1.48.0

* Tue Oct 04 2011 Vladimir V. Kamarzin <vvk@altlinux.org> 0.4.0-alt1
- 0.4.0 (Closes: #26403).

* Tue Jul 26 2011 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.3.21-alt1.1
- Rebuilt with Boost 1.47.0

* Wed May 04 2011 Vladimir V. Kamarzin <vvk@altlinux.org> 0.3.21-alt1
- Initial build for Sisyphus.

