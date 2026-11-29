%define _unpackaged_files_terminate_build 1

Group: Development/Java
Name:          glassfish-management-api
Version:       3.3.0
Release:       alt1
Summary:       GlassFish Common APIs
License:       BSD-3-Clause
URL:           https://github.com/eclipse-ee4j/orb-gmbal-commons
VCS:           https://github.com/eclipse-ee4j/orb-gmbal-commons.git

Source0:       %name-%version.tar
Patch0:        %name-system.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(junit:junit)

BuildArch:     noarch

%description
Common APIs for the GlassFish MBean Annotation Library and Eclipse ORB,
including AMX management, statistics and probe provider interfaces.

%package javadoc
Group: Development/Java
Summary:       Javadoc for %name
BuildArch: noarch

%description javadoc
This package contains javadoc for %name.

%prep
%setup -q
%patch0 -p1

%mvn_file :management-api %name

%build
%mvn_build -- -Dmaven.compiler.release=11

%install
%mvn_install

%files -f .mfiles
%doc --no-dereference LICENSE.md NOTICE.md

%files javadoc -f .mfiles-javadoc
%doc --no-dereference LICENSE.md NOTICE.md

%changelog
* Mon Nov 16 2026 Ivan Khanas <xeno@altlinux.org> 3.3.0-alt1
- New version.

* Sat May 25 2019 Igor Vlasenko <viy@altlinux.ru> 3.2.1-alt1_0.8.b002jpp8
- new version

* Tue Feb 05 2019 Igor Vlasenko <viy@altlinux.ru> 3.2.1-alt1_0.7.b002jpp8
- fc29 update

* Thu Apr 19 2018 Igor Vlasenko <viy@altlinux.ru> 3.2.1-alt1_0.6.b002jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 3.2.1-alt1_0.5.b002jpp8
- fc27 update

* Sun Oct 22 2017 Igor Vlasenko <viy@altlinux.ru> 3.2.1-alt1_0.4.b002jpp8
- new jpp release

* Tue Nov 22 2016 Igor Vlasenko <viy@altlinux.ru> 3.2.1-alt1_0.3.b002jpp8
- new fc release

* Tue Feb 02 2016 Igor Vlasenko <viy@altlinux.ru> 3.2.1-alt1_0.2.b002jpp8
- new version

* Tue Aug 26 2014 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt1_0.1.b001jpp7
- new release

