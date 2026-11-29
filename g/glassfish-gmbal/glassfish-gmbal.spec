%define _unpackaged_files_terminate_build 1

Group: Development/Java
Name:          glassfish-gmbal
Version:       4.1.2
Release:       alt1
Summary:       GlassFish MBean Annotation Library
License:       BSD-3-Clause and EPL-2.0
URL:           https://github.com/eclipse-ee4j/orb-gmbal
VCS:           https://github.com/eclipse-ee4j/orb-gmbal.git

Source0:       %name-%version.tar
Patch0:        %name-system.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.glassfish.external:management-api)
BuildRequires: mvn(org.glassfish.pfl:pfl-basic)
BuildRequires: mvn(org.glassfish.pfl:pfl-tf)
BuildRequires: mvn(org.glassfish.pfl:pfl-basic-tools)
BuildRequires: mvn(org.glassfish.pfl:pfl-tf-tools)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(junit:junit)

BuildArch:     noarch

%description
The GlassFish MBean Annotation Library uses annotations to create Open
MBeans. It provides AMX management integration and can also be used
with generic MBean tools outside GlassFish.
This package contains both the public API and its implementation.

%package javadoc
Group: Development/Java
Summary:       Javadoc for %name
BuildArch: noarch

%description javadoc
This package contains javadoc for %name.

%prep
%setup -q
%patch0 -p1

%mvn_file :gmbal %name
%mvn_file :gmbal-api-only %name-api-only

%build
%mvn_build -- -Dmaven.compiler.release=11

%install
%mvn_install

%files -f .mfiles
%doc --no-dereference LICENSE.md NOTICE.md

%files javadoc -f .mfiles-javadoc
%doc --no-dereference LICENSE.md NOTICE.md

%changelog
* Mon Nov 16 2026 Ivan Khanas <xeno@altlinux.org> 4.1.2-alt1
- New version.

* Sat May 25 2019 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt3_0.14.b003jpp8
- new version

* Tue Feb 05 2019 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt3_0.13.b003jpp8
- fc29 update

* Thu Apr 19 2018 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt3_0.12.b003jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt3_0.11.b003jpp8
- fc27 update

* Thu Nov 02 2017 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt3_0.10.b003jpp8
- new jpp release

* Wed Feb 10 2016 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt3_0.9.b003jpp8
- java8 mass update

* Sun Feb 07 2016 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt2jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies

* Wed Aug 27 2014 Igor Vlasenko <viy@altlinux.ru> 3.2.0-alt1_0.3.b003jpp7
- new release

