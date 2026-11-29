%define _unpackaged_files_terminate_build 1

Name: geolatte-geom
Version: 1.12
Release: alt1

Summary: Geometry model and spatial codecs for Java
License: LGPL-3.0-or-later AND GPL-2.0-or-later
Group: Development/Java
URL: https://github.com/GeoLatte/geolatte-geom
VCS: https://github.com/GeoLatte/geolatte-geom.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Keep-geometry-tests-independent-of-the-unavailable-G.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(jaxen:jaxen)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires: mvn(org.dom4j:dom4j)
BuildRequires: mvn(org.locationtech.jts:jts-core)
BuildRequires: mvn(org.slf4j:slf4j-api:2)
BuildRequires: mvn(tools.jackson.core:jackson-databind)

%description
GeoLatte provides geometry types, coordinate reference systems and
encoders and decoders for common spatial formats.

%package -n geolatte-geojson-core
Summary: GeoJSON types for GeoLatte
License: LGPL-3.0-or-later
Group: Development/Java

%description -n geolatte-geojson-core
Shared GeoJSON types used by the Jackson integrations.

%package -n geolatte-geojson-jackson2
Summary: GeoJSON integration for Jackson 2
License: LGPL-3.0-or-later
Group: Development/Java

%description -n geolatte-geojson-jackson2
Serialization and deserialization of GeoLatte geometries with Jackson 2.

%package -n geolatte-geojson-jackson3
Summary: GeoJSON integration for Jackson 3
License: LGPL-3.0-or-later
Group: Development/Java

%description -n geolatte-geojson-jackson3
Serialization and deserialization of GeoLatte geometries with Jackson 3.

%package javadoc
Summary: API documentation for GeoLatte
Group: Development/Java

%description javadoc
API documentation for the GeoLatte Java libraries.

%prep
%setup
%autopatch -p1
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%build
%mvn_package :geolatte %name
%mvn_package :geolatte-geom %name
%mvn_package :geolatte-geojson-core:jar:tests: __noinstall
%mvn_package :geolatte-geojson-core geolatte-geojson-core
%mvn_package :geolatte-geojson-jackson2 geolatte-geojson-jackson2
%mvn_package :geolatte-geojson-jackson3 geolatte-geojson-jackson3
%mvn_build -s

%install
%mvn_install

%files -f .mfiles-%name

%files -n geolatte-geojson-core -f .mfiles-geolatte-geojson-core

%files -n geolatte-geojson-jackson2 -f .mfiles-geolatte-geojson-jackson2

%files -n geolatte-geojson-jackson3 -f .mfiles-geolatte-geojson-jackson3

%files javadoc -f .mfiles-javadoc

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 1.12-alt1
- New version.
- Package the GeoJSON modules for Jackson 2 and 3.

* Wed Jun 19 2019 Igor Vlasenko <viy@altlinux.ru> 1.2.0-alt1_3jpp8
- new version

* Tue Jun 18 2019 Igor Vlasenko <viy@altlinux.ru> 0.14-alt2_7jpp8
- build with jts1.14

* Thu Apr 19 2018 Igor Vlasenko <viy@altlinux.ru> 0.14-alt1_7jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 0.14-alt1_6jpp8
- fc27 update

* Sun Oct 22 2017 Igor Vlasenko <viy@altlinux.ru> 0.14-alt1_5jpp8
- new jpp release

* Tue Nov 22 2016 Igor Vlasenko <viy@altlinux.ru> 0.14-alt1_4jpp8
- new fc release

* Tue Feb 09 2016 Igor Vlasenko <viy@altlinux.ru> 0.14-alt1_2jpp8
- new version
