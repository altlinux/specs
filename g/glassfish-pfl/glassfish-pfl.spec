%define _unpackaged_files_terminate_build 1

Group: Development/Java
Name:          glassfish-pfl
Version:       5.1.1
Release:       alt1
Summary:       GlassFish Primitive Function Library
License:       BSD-3-Clause and EPL-2.0
URL:           https://github.com/eclipse-ee4j/orb-gmbal-pfl
VCS:           https://github.com/eclipse-ee4j/orb-gmbal-pfl.git

Source0:       %name-%version.tar
Patch0:        %name-system.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.ow2.asm:asm)
BuildRequires: mvn(org.ow2.asm:asm-util)
BuildRequires: mvn(org.ow2.asm:asm-commons)
BuildRequires: mvn(jakarta.ejb:jakarta.ejb-api)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(junit:junit)

BuildArch:     noarch

%description
The GlassFish Primitive Function Library provides basic utilities,
dynamic code generation, object copying, timers and tracing tools.
It also includes the upstream test support library.

%package javadoc
Group: Development/Java
Summary:       Javadoc for %name
BuildArch: noarch

%description javadoc
This package contains javadoc for %name.

%prep
%setup -q
%patch0 -p1

%build
%mvn_build -- -Dmaven.compiler.release=11

%install
%mvn_install

%files -f .mfiles
%doc --no-dereference LICENSE.md NOTICE.md

%files javadoc -f .mfiles-javadoc
%doc --no-dereference LICENSE.md NOTICE.md

%changelog
* Mon Nov 16 2026 Ivan Khanas <xeno@altlinux.org> 5.1.1-alt1
- New version.

* Sat May 25 2019 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt2_0.15.b001jpp8
- new version

* Tue Feb 05 2019 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt2_0.14.b001jpp8
- fc29 update

* Thu Apr 19 2018 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt2_0.13.b001jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt2_0.12.b001jpp8
- fc27 update

* Thu Nov 02 2017 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt2_0.11.b001jpp8
- new jpp release

* Tue Nov 22 2016 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt2_0.10.b001jpp8
- new fc release

* Tue Feb 02 2016 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt2_0.9.b001jpp8
- new version

* Fri Sep 05 2014 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt2_0.3.b001jpp7
- new release

* Wed Aug 27 2014 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt1_0.3.b001jpp7
- new release

