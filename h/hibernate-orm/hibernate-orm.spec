%define _unpackaged_files_terminate_build 1

Name: hibernate-orm
Version: 7.4.17
Release: alt1

Summary: Hibernate ORM runtime and build tooling
License: Apache-2.0
Group: Development/Java
URL: https://hibernate.org/orm/
VCS: https://github.com/hibernate/hibernate-orm.git
BuildArch: noarch

Source: %name-%version.tar
Source1: 0016-limit-32-bit-gradle-heap.patch
Patch1: 0001-disable-build-scans-and-remote-cache.patch
Patch2: 0002-omit-spotless.patch
Patch3: 0003-use-system-yasson.patch
Patch4: 0004-omit-embedded-maven-helper.patch
Patch5: 0005-read-version-from-jar-metadata.patch
Patch6: 0006-use-system-runtime-and-test-dependencies.patch
Patch7: 0007-use-current-jakarta-cdi.patch
Patch8: 0008-omit-forbidden-apis-plugin.patch
Patch9: 0009-publish-gradle-plugin.patch
Patch10: 0010-scope-enterprisedb-driver.patch
Patch11: 0011-build-without-oracle-jdbc.patch
Patch12: 0012-omit-oracle-oson.patch
Patch13: 0013-use-jdk-javadoc-stylesheet.patch
Patch14: 0014-resolve-maven-test-publication-lazily.patch
Patch15: 0015-exclude-ant-formatter.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: biz-aQute-bnd-gradle-plugins
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-xml)
BuildRequires: mvn(com.mchange:c3p0)
BuildRequires: mvn(io.agroal:agroal-pool)
BuildRequires: mvn(io.micrometer:micrometer-core)
BuildRequires: mvn(io.smallrye:jandex)
BuildRequires: mvn(jakarta.authorization:jakarta.authorization-api)
BuildRequires: mvn(jakarta.cdi:jakarta.cdi-api)
BuildRequires: mvn(jakarta.inject:jakarta.inject-api)
BuildRequires: mvn(jakarta.json.bind:jakarta.json.bind-api)
BuildRequires: mvn(jakarta.persistence:jakarta.persistence-api)
BuildRequires: mvn(jakarta.transaction:jakarta.transaction-api)
BuildRequires: mvn(jakarta.validation:jakarta.validation-api)
BuildRequires: mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires: mvn(javax.cache:cache-api)
BuildRequires: mvn(net.bytebuddy:byte-buddy)
BuildRequires: mvn(org.antlr:antlr4)
BuildRequires: mvn(org.antlr:antlr4-runtime)
BuildRequires: mvn(org.apache.ant:ant)
BuildRequires: mvn(org.apache.commons:commons-collections4)
BuildRequires: mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires: mvn(org.apache.maven.shared:file-management)
BuildRequires: mvn(org.apache.maven:maven-core)
BuildRequires: mvn(org.apache.maven:maven-plugin-api)
BuildRequires: mvn(org.checkerframework:checker-qual)
BuildRequires: mvn(org.eclipse.yasson:yasson)
BuildRequires: mvn(org.freemarker:freemarker)
BuildRequires: mvn(org.geolatte:geolatte-geom)
BuildRequires: mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires: mvn(org.glassfish.jaxb:jaxb-xjc)
BuildRequires: mvn(org.gradlex:maven-plugin-development)
BuildRequires: mvn(org.hibernate.models:hibernate-models)
BuildRequires: mvn(org.jboss.logging:jboss-logging)
BuildRequires: mvn(org.jboss.logging:jboss-logging-annotations)
BuildRequires: mvn(org.jboss.logging:jboss-logging-processor)
BuildRequires: mvn(org.jetbrains.gradle.plugin.idea-ext:gradle-idea-ext)
BuildRequires: mvn(org.jsoup:jsoup)
BuildRequires: mvn(org.patrodyne.jvnet:hisrc-basicjaxb-plugins)
BuildRequires: mvn(org.patrodyne.jvnet:hisrc-basicjaxb-tools)
BuildRequires: mvn(org.postgresql:postgresql)
BuildRequires: mvn(tools.jackson.core:jackson-databind)
BuildRequires: mvn(tools.jackson.dataformat:jackson-dataformat-xml)

%description
Hibernate ORM provides object-relational mapping and persistence services
for Java applications.

%package -n hibernate-core
Summary: Hibernate ORM core library
Group: Development/Java

%description -n hibernate-core
Hibernate ORM provides object-relational mapping and persistence services
for Java applications.

%package -n hibernate-agroal
Summary: Agroal connection pool integration
Group: Development/Java

%description -n hibernate-agroal
Use the Agroal JDBC connection pool with Hibernate ORM.

%package -n hibernate-c3p0
Summary: C3P0 connection pool integration
Group: Development/Java

%description -n hibernate-c3p0
Use the C3P0 JDBC connection pool with Hibernate ORM.

%package -n hibernate-community-dialects
Summary: Community Hibernate ORM dialects
Group: Development/Java

%description -n hibernate-community-dialects
SQL dialects contributed and maintained by the Hibernate community.

%package -n hibernate-envers
Summary: Revision tracking for Hibernate entities
Group: Development/Java

%description -n hibernate-envers
Record and query revisions of persistent Hibernate entities.

%package -n hibernate-jcache
Summary: JCache integration for Hibernate ORM
Group: Development/Java

%description -n hibernate-jcache
Use a JCache provider for the Hibernate second-level cache.

%package -n hibernate-jfr
Summary: Java Flight Recorder events for Hibernate ORM
Group: Development/Java

%description -n hibernate-jfr
Record Hibernate ORM events in Java Flight Recorder.

%package -n hibernate-micrometer
Summary: Micrometer metrics for Hibernate ORM
Group: Development/Java

%description -n hibernate-micrometer
Publish Hibernate ORM statistics to a Micrometer meter registry.

%package -n hibernate-scan-jandex
Summary: Jandex scanner for Hibernate ORM
Group: Development/Java

%description -n hibernate-scan-jandex
Discover managed classes and mapping files using Jandex.

%package -n hibernate-spatial
Summary: Spatial data support for Hibernate ORM
Group: Development/Java

%description -n hibernate-spatial
Map spatial objects and queries with Hibernate ORM.

%package -n hibernate-platform
Summary: Hibernate ORM Maven platform
Group: Development/Java

%description -n hibernate-platform
The Hibernate ORM bill of materials for aligning Maven artifact versions.

%package -n hibernate-ant
Summary: Ant tasks for Hibernate ORM
Group: Development/Java

%description -n hibernate-ant
Generate Java sources and mapping files from databases with Ant.

%package -n hibernate-gradle-plugin
Summary: Gradle plugin for Hibernate ORM
Group: Development/Java

%description -n hibernate-gradle-plugin
Integrate Hibernate bytecode enhancement and tooling into Gradle builds.

%package -n hibernate-maven-plugin
Summary: Maven plugin for Hibernate ORM
Group: Development/Java

%description -n hibernate-maven-plugin
Integrate Hibernate bytecode enhancement and tooling into Maven builds.

%package -n hibernate-reveng
Summary: Reverse engineering tools for Hibernate ORM
Group: Development/Java

%description -n hibernate-reveng
Generate Java sources and mappings using an existing database schema.

%prep
%setup
%autopatch -p1
if [ "$(getconf LONG_BIT)" = 32 ]; then
    patch -p1 < %SOURCE1
fi

%build
gradle --offline --configure-on-demand --max-workers=4 -Porm.jdk.min=21 \
    :hibernate-core:publishPublishedArtifactsPublicationToMavenLocal \
    :hibernate-agroal:publishPublishedArtifactsPublicationToMavenLocal \
    :hibernate-c3p0:publishPublishedArtifactsPublicationToMavenLocal \
    :hibernate-community-dialects:publishPublishedArtifactsPublicationToMavenLocal \
    :hibernate-envers:publishPublishedArtifactsPublicationToMavenLocal \
    :hibernate-jcache:publishPublishedArtifactsPublicationToMavenLocal \
    :hibernate-jfr:publishPublishedArtifactsPublicationToMavenLocal \
    :hibernate-micrometer:publishPublishedArtifactsPublicationToMavenLocal \
    :hibernate-scan-jandex:publishPublishedArtifactsPublicationToMavenLocal \
    :hibernate-spatial:publishPublishedArtifactsPublicationToMavenLocal \
    :hibernate-ant:publishToMavenLocal \
    :hibernate-gradle-plugin:publishToMavenLocal \
    :hibernate-maven-plugin:publishToMavenLocal \
    :hibernate-reveng:publishToMavenLocal \
    :hibernate-platform:publishToMavenLocal

%install
%mvn_package :hibernate-core core
%mvn_package :hibernate-ant ant
%mvn_package :hibernate-gradle-plugin gradle-plugin
%mvn_package :hibernate-maven-plugin maven-plugin
%mvn_package :hibernate-reveng reveng
%mvn_package :org.hibernate.orm.gradle.plugin gradle-plugin
%mvn_package :hibernate-agroal agroal
%mvn_package :hibernate-c3p0 c3p0
%mvn_package :hibernate-community-dialects community-dialects
%mvn_package :hibernate-envers envers
%mvn_package :hibernate-jcache jcache
%mvn_package :hibernate-jfr jfr
%mvn_package :hibernate-micrometer micrometer
%mvn_package :hibernate-scan-jandex scan-jandex
%mvn_package :hibernate-spatial spatial
%mvn_package :hibernate-platform platform
repo=%_mavenrepolocal/repository/org/hibernate/orm
orm_version=%version.Final
for module in core agroal ant c3p0 community-dialects envers gradle-plugin \
    jcache jfr maven-plugin micrometer reveng scan-jandex spatial; do
    artifact="hibernate-$module-$orm_version"
    dir="$repo/hibernate-$module/$orm_version"
    %mvn_artifact "$dir/$artifact.pom" "$dir/$artifact.jar"
done
dir="$repo/hibernate-platform/$orm_version"
%mvn_artifact "$dir/hibernate-platform-$orm_version.pom"
marker=org.hibernate.orm.gradle.plugin
%mvn_artifact "$repo/$marker/$orm_version/$marker-$orm_version.pom"
%gradle_install

%files -n hibernate-core -f .mfiles-core
%doc LICENSE.txt

%files -n hibernate-agroal -f .mfiles-agroal

%files -n hibernate-c3p0 -f .mfiles-c3p0

%files -n hibernate-community-dialects -f .mfiles-community-dialects

%files -n hibernate-envers -f .mfiles-envers

%files -n hibernate-jcache -f .mfiles-jcache

%files -n hibernate-jfr -f .mfiles-jfr

%files -n hibernate-micrometer -f .mfiles-micrometer

%files -n hibernate-scan-jandex -f .mfiles-scan-jandex

%files -n hibernate-spatial -f .mfiles-spatial

%files -n hibernate-platform -f .mfiles-platform

%files -n hibernate-ant -f .mfiles-ant

%files -n hibernate-gradle-plugin -f .mfiles-gradle-plugin

%files -n hibernate-maven-plugin -f .mfiles-maven-plugin

%files -n hibernate-reveng -f .mfiles-reveng

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 7.4.17-alt1
- New version.
- Package the Hibernate runtime modules separately.
- Build without the proprietary Oracle JDBC driver.

* Sat Feb 06 2016 Igor Vlasenko <viy@altlinux.ru> 4.3.5-alt0.1jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies

