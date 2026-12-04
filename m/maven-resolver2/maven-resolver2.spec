Name:           maven-resolver2
Version:        2.0.26
Release:        alt1

License:        Apache-2.0
Summary:        Apache Maven Artifact Resolver
Group:          Development/Java
URL:            https://maven.apache.org/resolver/
VCS:            https://github.com/apache/maven-resolver

Source0:        %name-%version.tar
Patch0:         0001-Select-Resolver-modules-with-available-dependencies.patch
Patch1:         0002-Use-system-module-names-in-the-SPI-descriptor.patch

BuildRequires(pre):  rpm-macros-java
BuildRequires:  maven-local

BuildRequires:  mvn(org.apache.maven:maven-parent:pom:)
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  java-21-openjdk-devel
BuildRequires:  mvn(org.slf4j:slf4j-simple:2)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j:2)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(com.google.jimfs:jimfs)
BuildRequires:  mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-surefire-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-provider-api)
BuildRequires:  mvn(org.bouncycastle:bcpg-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires:  mvn(org.codehaus.plexus:plexus-testing)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.openjdk.jmh:jmh-core)
BuildRequires:  mvn(org.openjdk.jmh:jmh-generator-annprocess)

BuildArch:      noarch

%description
Apache Maven Artifact Resolver is a library for working with artifact
repositories and dependency resolution. Maven Artifact Resolver deals with the
specification of local repository, remote repository, developer workspaces,
artifact transports and artifact resolution.

%javadoc_package

%prep
%setup
%autopatch -p1
%pom_remove_dep org.eclipse.jetty:jetty-bom
%pom_remove_plugin -r :japicmp-maven-plugin
%pom_xpath_set pom:properties/pom:version.slf4j 2
# The aggregate Javadoc includes IPC sources targeting Java 17.
%pom_add_plugin org.fedoraproject.xmvn:xmvn-mojo . \
    '<configuration><release>17</release><ignoreJPMS>true</ignoreJPMS></configuration>'

%mvn_package org.apache.maven.resolver:maven-resolver-test-util __noinstall
%mvn_file org.apache.maven.resolver:{*} %name/@1
%mvn_compat_version org.apache.maven.resolver:{*} %version

%build
%mvn_build

%install
%mvn_install

%files -f .mfiles
%doc README.md

%changelog
* Fri Dec 04 2026 Ivan Khanas <xeno@altlinux.org> 2.0.26-alt1
- Build the parallel Maven Resolver 2 package.

* Sun Aug 23 2026 Evgeniy Serov <scala@altlinux.org> 1:1.9.27-alt1
- Automatically updated to 1.9.27.

* Fri Aug 21 2026 Evgeniy Serov <scala@altlinux.org> 1:1.9.22-alt1
- Updated to 1.9.22.

* Mon Aug 17 2026 Evgeniy Serov <scala@altlinux.org> 1:1.9.10-alt1
- Updated to 1.9.10.

* Tue May 12 2026 Evgeniy Serov <scala@altlinux.org> 1:1.6.3-alt4
- Removed maven-enforcer-plugin from build.

* Sun Apr 05 2026 Evgeniy Serov <scala@altlinux.org> 1:1.6.3-alt3
- Cleanup spec.
- Enabled previously disabled modules.

* Tue Dec 09 2025 Anton Meleshnikov <alton@altlinux.org> 1:1.6.3-alt2
- fixed FTBFS (disabled tests)

* Fri Apr 18 2025 Anton Meleshnikov <alton@altlinux.org> 1:1.6.3-alt1
- new version

* Wed Apr 16 2025 Anton Meleshnikov <alton@altlinux.org> 1:1.6.2-alt1jpp11
- new version

* Sun Jul 10 2022 Igor Vlasenko <viy@altlinux.org> 1:1.6.1-alt2_5jpp11
- added proper Obsoletes/Confilcts:

* Wed Aug 18 2021 Igor Vlasenko <viy@altlinux.org> 1:1.6.1-alt1_5jpp11
- new version

* Thu Jun 10 2021 Igor Vlasenko <viy@altlinux.org> 1:1.4.2-alt1_5jpp11
- fc34 update

* Tue Jun 01 2021 Igor Vlasenko <viy@altlinux.org> 1:1.4.2-alt1_3jpp11
- new version

* Wed May 12 2021 Igor Vlasenko <viy@altlinux.org> 1:1.4.1-alt1_2jpp8
- new version

* Fri Oct 09 2020 Igor Vlasenko <viy@altlinux.ru> 1:1.3.3-alt1_2jpp8
- new version

* Wed Jul 10 2019 Igor Vlasenko <viy@altlinux.ru> 1:1.3.1-alt1_2jpp8
- new version

* Thu May 31 2018 Igor Vlasenko <viy@altlinux.ru> 1:1.1.1-alt1_2jpp8
- java update

* Tue May 08 2018 Igor Vlasenko <viy@altlinux.ru> 1:1.1.0-alt1_2jpp8
- java update

* Wed Nov 22 2017 Igor Vlasenko <viy@altlinux.ru> 1:1.1.0-alt1_1jpp8
- new version

* Sun Nov 19 2017 Igor Vlasenko <viy@altlinux.ru> 1:1.0.3-alt1_7jpp8
- new version

