Name: apache-jena
Version: 6.3.0
Release: alt1

Group: Development/Java
Summary: Apache Jena RDF framework modules
License: Apache-2.0
URL: https://jena.apache.org/
VCS: https://github.com/apache/jena.git
BuildArch: noarch

Source0: %name-%version.tar
Patch0: jena-provider-compat.patch
Patch1: jena-hasher-test-environment.patch
Patch2: jena-arq-offline-jsonld-tests.patch
Patch3: jena-arq-timeout-tests.patch
Patch4: jena-arq-system-commons-math.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.enforcer:enforcer-rules)
BuildRequires: mvn(org.apache.maven.enforcer:enforcer-api)
BuildRequires: mvn(com.github.andrewoma.dexx:collection)
BuildRequires: mvn(org.apache.thrift:libthrift)
BuildRequires: mvn(org.roaringbitmap:RoaringBitmap)
BuildRequires: mvn(org.apache:apache:pom:)
BuildRequires: mvn(org.apache.logging.log4j:log4j-bom:pom:)
BuildRequires: mvn(org.apache.logging.log4j:log4j-core)
BuildRequires: mvn(org.apache.logging.log4j:log4j-slf4j-impl)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(org.junit.platform:junit-platform-suite)
BuildRequires: mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.slf4j:slf4j-api)
BuildRequires: mvn(org.slf4j:jcl-over-slf4j)
BuildRequires: mvn(org.slf4j:jul-to-slf4j)
BuildRequires: mvn(org.apache.commons:commons-csv)
BuildRequires: mvn(org.apache.commons:commons-math3)
BuildRequires: mvn(org.apache.commons:commons-collections4)
BuildRequires: mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.awaitility:awaitility)
BuildRequires: mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires: mvn(com.apicatalog:titanium-json-ld)
BuildRequires: mvn(org.glassfish:jakarta.json)
BuildRequires: mvn(com.google.protobuf:protobuf-java)

%description
Apache Jena is a Java framework for RDF and SPARQL. This package provides
the Maven parent POM used by the separately packaged Jena modules.

%package iri3986
Summary: Apache Jena IRI 3986 module
Group: Development/Java

%description iri3986
Apache Jena's IRI 3986 module.

%package langtag
Summary: Apache Jena language tag module
Group: Development/Java

%description langtag
Apache Jena's language tag module.

%package base
Summary: Apache Jena base module
Group: Development/Java

%description base
Apache Jena's base module.

%package core
Summary: Apache Jena core module
Group: Development/Java

%description core
Apache Jena's RDF core module.

%package arq
Summary: Apache Jena ARQ module
Group: Development/Java

%description arq
Apache Jena's ARQ query module.

%prep
%setup -q
%autopatch -p1
# The scripting tests need a GraalJS runtime.
surefire='pom:plugin[pom:artifactId="maven-surefire-plugin"]/pom:configuration'
%pom_xpath_inject "$surefire" \
    '<excludes><exclude>**/TS_FunctionScripting.java</exclude></excludes>' \
    jena-arq
%pom_remove_dep org.graalvm.js:js-scriptengine jena-arq
%pom_remove_dep org.graalvm.js:js-community jena-arq
%pom_change_dep org.apache.commons:commons-math4-legacy \
    org.apache.commons:commons-math3:3.6.1:test jena-arq
%pom_remove_plugin org.cyclonedx:cyclonedx-maven-plugin
%pom_remove_plugin org.apache.rat:apache-rat-plugin
# XMvn uses the system Maven lifecycle defaults.
%pom_xpath_remove //pom:requirePluginVersions
# The system JAR plugin expects a non-empty manifest module name.
%pom_xpath_inject pom:project \
    "<properties>\
    <automatic.module.name>org.apache.jena.iri3986x</automatic.module.name>\
    </properties>" jena-iri3986
%pom_remove_plugin :maven-source-plugin \
    jena-langtag jena-base jena-core jena-arq
%pom_remove_plugin :maven-javadoc-plugin \
    jena-iri3986 jena-langtag jena-base jena-core jena-arq

%build
%mvn_package org.apache.jena:jena %name
%mvn_package org.apache.jena:jena-iri3986 %name-iri3986
%mvn_package org.apache.jena:jena-langtag %name-langtag
%mvn_package org.apache.jena:jena-base %name-base
%mvn_package org.apache.jena:jena-core %name-core
%mvn_package org.apache.jena:jena-arq %name-arq
%mvn_build -s -j -- -pl jena-base,jena-core,jena-arq -am

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE NOTICE

%files iri3986 -f .mfiles-%name-iri3986
%files langtag -f .mfiles-%name-langtag
%files base -f .mfiles-%name-base
%files core -f .mfiles-%name-core
%files arq -f .mfiles-%name-arq

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 6.3.0-alt1
- New version.

* Mon Nov 23 2026 Ivan Khanas <xeno@altlinux.org> 5.6.0-alt1
- Package Apache Jena 5.6.0 for the SPDX RDF store.
- Split the Maven modules into separate packages.
- Use system dependencies and run offline tests.
