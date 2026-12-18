%define sover 9
%def_enable boost
%def_enable check
%def_enable java

%define stdxx 17

Name: libphonenumber
Version: 9.0.46
Release: alt1

Summary: Library to handle international phone numbers
License: Apache-2.0 and BSD-3-Clause and MIT
Group: System/Libraries
Url: https://github.com/google/libphonenumber

Vcs: https://github.com/google/libphonenumber.git

Source: %url/archive/v%version/%name-%version.tar.gz
# link libgeocoding against libphonenumber
Patch1: %name-8.13.4-alt-link.patch
Patch2: %name-9.0.16-alt-fix-nostatic-build.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake gcc-c++
BuildRequires: libicu-devel
BuildRequires: protobuf-compiler
BuildRequires: libprotobuf-devel
# required libabseil-cpp built with -DCMAKE_POSITION_INDEPENDENT_CODE=ON
BuildRequires: libabseil-cpp-devel >= 20211102.0-alt3
BuildRequires: /proc /dev/pts /usr/bin/java
%if_enabled java
BuildRequires(pre): rpm-macros-java
BuildRequires: rpm-build-java
BuildRequires: java-devel
BuildRequires: maven-local
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.mockito:mockito-core)
%endif
%{?_enable_boost:BuildRequires: boost-devel}
%{?_enable_check:BuildRequires: ctest libgtest-devel}

%description
Google's common C++ library for parsing, formatting, storing and validating
international phone numbers.

%package devel
Summary: Development files for %name
Group: Development/C++
Requires: %name = %EVR
%{?_enable_boost:Requires: boost-devel}

%description devel
The %name-devel package contains libraries and header files for
developing applications that use %name.

%if_enabled java
%package java
Summary: Java library for international phone numbers
Group: Development/Java
BuildArch: noarch

%description java
Google's Java library for parsing, formatting and validating phone numbers.

%package java-prefixmapper
Summary: Phone number prefix mappings for libphonenumber
Group: Development/Java
BuildArch: noarch

%description java-prefixmapper
Shared prefix lookups for carrier mapping and offline geocoding.

%package java-carrier
Summary: Phone number carrier mapping for libphonenumber
Group: Development/Java
BuildArch: noarch

%description java-carrier
Looks up the original carrier associated with a phone number prefix.

%package java-geocoder
Summary: Offline phone number geocoder for libphonenumber
Group: Development/Java
BuildArch: noarch

%description java-geocoder
Looks up a geographic description for a phone number.

%package java-javadoc
Summary: API documentation for the libphonenumber Java libraries
Group: Development/Documentation
#BuildArch: noarch

%description java-javadoc
API documentation for the libphonenumber Java libraries.
%endif

%prep
%setup -n %name-%version/cpp
%patch1 -b .link
%patch2 -b .static

%ifarch %e2k
# the problematic warning actually sits in protobuf (-Winvalid-offsetof)
sed -i 's/-Werror/-Wno-error/g' {,../tools/cpp/}CMakeLists.txt
%endif

%if_enabled java
pushd ../java
%pom_disable_module demo
%pom_remove_plugin org.sonatype.central:central-publishing-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
# The Animal Sniffer check requires an unavailable Java 5 signature.
%pom_remove_plugin org.codehaus.mojo:animal-sniffer-maven-plugin \
    carrier geocoder internal/prefixmapper libphonenumber
popd
%endif

%build
# since abseil-cpp-20260107.1
%add_optflags -Wno-error=deprecated-declarations
%cmake \
    %{?_disable_check:-DBUILD_TESTING=OFF} \
    -DBUILD_SHARED_LIBS=ON \
    -DBUILD_STATIC_LIB=OFF \
    -DCMAKE_CXX_STANDARD=%stdxx \
    %{?_disable_boost:-DUSE_BOOST=OFF}
%nil
%cmake_build

%if_enabled java
pushd ../java
%mvn_package :libphonenumber-parent java
%mvn_package :libphonenumber java
%mvn_package :libphonenumber:jar:no-metadata java
%mvn_package :prefixmapper java-prefixmapper
%mvn_package :carrier java-carrier
%mvn_package :geocoder java-geocoder
%mvn_build -s
popd
%endif

%install
%cmake_install

%if_enabled java
pushd ../java
%mvn_install
popd
%endif

%check
%cmake_build -t tests

%files
%_libdir/%name.so.%{sover}*
%_libdir/libgeocoding.so.%{sover}*
%doc README

%files devel
%_includedir/phonenumbers/
%_libdir/libgeocoding.so
%_libdir/%name.so
%_libdir/cmake/%name/

%if_enabled java
%files java -f ../java/.mfiles-java
%doc ../LICENSE

%files java-prefixmapper -f ../java/.mfiles-java-prefixmapper

%files java-carrier -f ../java/.mfiles-java-carrier

%files java-geocoder -f ../java/.mfiles-java-geocoder

%files java-javadoc -f ../java/.mfiles-javadoc
%endif

%changelog
* Thu Dec 17 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.46-alt1
- 9.0.46
- made -java-javadoc subpackage arch-dependent

* Tue Nov 24 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.44-alt1.1
- new -java* subpackages by xeno@ (ALT #61649)

* Wed Nov 18 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.44-alt1
- 9.0.44

* Wed Nov 04 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.43-alt1
- 9.0.43

* Fri Oct 23 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.42-alt1
- 9.0.42

* Thu Oct 08 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.41-alt1
- 9.0.41

* Sat Sep 26 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.40-alt1
- 9.0.40

* Thu Aug 27 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.38-alt1
- 9.0.38

* Thu Jul 30 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.36-alt1
- 9.0.36

* Sat Jul 25 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.35-alt1.2
- enabled build with boost again

* Wed Jul 22 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.35-alt1.1
- rebuilt without boost

* Thu Jul 16 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.35-alt1
- 9.0.35

* Fri Jul 03 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.34-alt1
- 9.0.34

* Fri Jun 19 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.33-alt1
- 9.0.33

* Wed Jun 03 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.32-alt1
- 9.0.32

* Fri May 22 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.31-alt1
- 9.0.31

* Wed May 06 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.30-alt1
- 9.0.30

* Thu Apr 23 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.29-alt1
- 9.0.29
- fixed build with gcc-15, abseil-cpp-20260107.1

* Thu Apr 09 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.28-alt1
- 9.0.28

* Fri Mar 13 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.26-alt1
- 9.0.26

* Thu Feb 12 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.24-alt1
- 9.0.24

* Fri Jan 30 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.23-alt1
- 9.0.23

* Wed Jan 14 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.22-alt1
- 9.0.22

* Thu Dec 18 2025 Yuri N. Sedunov <aris@altlinux.org> 9.0.21-alt1
- 9.0.21

* Fri Dec 05 2025 Yuri N. Sedunov <aris@altlinux.org> 9.0.20-alt1
- 9.0.20

* Fri Nov 21 2025 Yuri N. Sedunov <aris@altlinux.org> 9.0.19-alt1
- 9.0.19

* Sat Nov 08 2025 Yuri N. Sedunov <aris@altlinux.org> 9.0.18-alt1
- 9.0.18

* Fri Oct 24 2025 Yuri N. Sedunov <aris@altlinux.org> 9.0.17-alt1
- 9.0.17

* Fri Oct 10 2025 Yuri N. Sedunov <aris@altlinux.org> 9.0.16-alt1
- 9.0.16

* Thu Sep 25 2025 Yuri N. Sedunov <aris@altlinux.org> 9.0.15-alt1
- 9.0.15

* Thu Sep 11 2025 Yuri N. Sedunov <aris@altlinux.org> 9.0.14-alt1
- 9.0.14

* Fri Aug 29 2025 Yuri N. Sedunov <aris@altlinux.org> 9.0.13-alt1
- 9.0.13

* Thu Aug 14 2025 Yuri N. Sedunov <aris@altlinux.org> 9.0.12-alt1
- 9.0.12

* Sat Aug 02 2025 Yuri N. Sedunov <aris@altlinux.org> 9.0.11-alt1
- 9.0.11

* Fri Jul 18 2025 Yuri N. Sedunov <aris@altlinux.org> 9.0.10-alt1
- 9.0.10

* Mon Jul 07 2025 Yuri N. Sedunov <aris@altlinux.org> 9.0.9-alt1
- 9.0.9

* Wed Feb 26 2025 Michael Shigorin <mike@altlinux.org> 8.13.55-alt2
- fix c++ standard version specification (ilyakurdyukov@)

* Fri Feb 14 2025 Yuri N. Sedunov <aris@altlinux.org> 8.13.55-alt1
- 8.13.55

* Fri Jan 31 2025 Yuri N. Sedunov <aris@altlinux.org> 8.13.54-alt1
- 8.13.54

* Wed Jan 15 2025 Yuri N. Sedunov <aris@altlinux.org> 8.13.53-alt1
- 8.13.53

* Fri Dec 13 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.52-alt1
- 8.13.52

* Fri Nov 15 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.50-alt1
- 8.13.50

* Thu Oct 31 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.49-alt1
- 8.13.49

* Fri Oct 18 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.48-alt1
- 8.13.48

* Thu Sep 05 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.45-alt1
- 8.13.45

* Thu Aug 22 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.44-alt1
- 8.13.44

* Thu Aug 08 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.43-alt1
- 8.13.43

* Wed Jul 24 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.42-alt1
- 8.13.42

* Fri Jul 12 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.41-alt1
- 8.13.41

* Sat Jun 29 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.40-alt1
- 8.13.40

* Fri Jun 14 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.39-alt1
- 8.13.39

* Fri May 31 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.38-alt1
- 8.13.38

* Thu May 16 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.37-alt1
- 8.13.37

* Thu May 02 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.36-alt1
- 8.13.36

* Fri Apr 19 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.35-alt1
- 8.13.35

* Wed Apr 03 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.34-alt1
- 8.13.34

* Fri Mar 22 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.33-alt1
- 8.13.33

* Sat Mar 09 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.32-alt1
- 8.13.32

* Fri Mar 01 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.31-alt1.1
- E2K: ftbfs workaround (ilyakurdyukov@)

* Sat Feb 24 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.31-alt1
- 8.13.31

* Fri Feb 09 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.30-alt1
- 8.13.30

* Fri Jan 26 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.29-alt1
- 8.13.29

* Sun Jan 14 2024 Yuri N. Sedunov <aris@altlinux.org> 8.13.28-alt1
- 8.13.28

* Thu Dec 07 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.27-alt1
- 8.13.27

* Thu Nov 23 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.26-alt1
- 8.13.26

* Thu Nov 09 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.25-alt1
- 8.13.25

* Sat Oct 28 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.24-alt1
- 8.13.24

* Fri Sep 29 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.22-alt1
- 8.13.22

* Wed Sep 20 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.21-alt1
- 8.13.21

* Fri Sep 01 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.20-alt1
- 8.13.20

* Sat Aug 19 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.19-alt1
- 8.13.19

* Thu Aug 03 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.18-alt1
- 8.13.18

* Thu Jul 20 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.17-alt1
- 8.13.17

* Sat Jul 08 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.16-alt1
- 8.13.16

* Thu Jun 22 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.15-alt1
- 8.13.15

* Sun Jun 11 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.14-alt1
- 8.13.14

* Sat May 27 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.13-alt1
- 8.13.13

* Fri May 12 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.12-alt1
- 8.13.12

* Thu Apr 27 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.11-alt1
- 8.13.11

* Tue Apr 18 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.10-alt1
- 8.13.10

* Thu Mar 30 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.9-alt1
- 8.13.9

* Wed Mar 22 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.8-alt1
- 8.13.8

* Fri Feb 24 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.7-alt1
- 8.13.7

* Wed Feb 08 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.6-alt1
- 8.13.6

* Mon Jan 09 2023 Yuri N. Sedunov <aris@altlinux.org> 8.13.4-alt1
- 8.13.4

* Fri Dec 23 2022 Yuri N. Sedunov <aris@altlinux.org> 8.13.3-alt1
- 8.13.3

* Thu Dec 08 2022 Yuri N. Sedunov <aris@altlinux.org> 8.13.2-alt1
- 8.13.2

* Sat Nov 19 2022 Yuri N. Sedunov <aris@altlinux.org> 8.13.1-alt1
- 8.13.1

* Sun Nov 13 2022 Yuri N. Sedunov <aris@altlinux.org> 8.13.0-alt1
- 8.13.0

* Wed Oct 12 2022 Yuri N. Sedunov <aris@altlinux.org> 8.12.57-alt1
- 8.12.57

* Sat Sep 10 2022 Yuri N. Sedunov <aris@altlinux.org> 8.12.55-alt1
- 8.12.55

* Tue Aug 30 2022 Yuri N. Sedunov <aris@altlinux.org> 8.12.54-alt1
- first build for Sisyphus



