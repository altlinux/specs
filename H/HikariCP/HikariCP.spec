%def_without bootstrap

Group: Development/Java
BuildRequires(pre): rpm-macros-java
Name:          HikariCP
Version:       7.1.0
Release:       alt1
Summary:       JDBC Connection Pool
License:       Apache-2.0
URL:           https://github.com/brettwooldridge/HikariCP/
VCS:           https://github.com/brettwooldridge/HikariCP.git
Source0:       %name-%version.tar

BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.slf4j:slf4j-api)
BuildRequires: mvn(org.javassist:javassist)
BuildRequires: mvn(io.micrometer:micrometer-core)
%if_without bootstrap
BuildRequires: mvn(org.hibernate.orm:hibernate-core)
%endif
BuildRequires: mvn(io.dropwizard.metrics:metrics-core)
BuildRequires: mvn(io.dropwizard.metrics:metrics-healthchecks)
BuildRequires: mvn(io.dropwizard.metrics5:metrics-core)
BuildRequires: mvn(io.prometheus:simpleclient)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires: mvn(org.jacoco:jacoco-maven-plugin)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.apache.commons:commons-csv)
BuildRequires: mvn(org.apache.commons:commons-compress)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(com.h2database:h2)
BuildRequires: mvn(org.postgresql:postgresql)
BuildRequires: mvn(org.apache.logging.log4j:log4j-api)
BuildRequires: mvn(org.apache.logging.log4j:log4j-core)
BuildRequires: mvn(org.slf4j:slf4j-simple)

BuildArch:     noarch

%description
Fast, simple, reliable. HikariCP is a "zero-overhead" production
ready JDBC connection pool.

%prep
%setup -q

%pom_remove_plugin :maven-javadoc-plugin

%if_with bootstrap
# Break the Hibernate/HikariCP production cycle; default packaging stays full.
%pom_remove_dep org.hibernate.orm:hibernate-core
%pom_xpath_inject "pom:build/pom:pluginManagement/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" '<excludes><exclude>com/zaxxer/hikari/hibernate/**</exclude></excludes>'
%pom_xpath_inject "pom:build/pom:pluginManagement/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:testExcludes" '<testExclude>com/zaxxer/hikari/pool/TestHibernate.java</testExclude>'
sed -i '/requires static org.hibernate.orm.core;/d; /exports com.zaxxer.hikari.hibernate;/d' src/main/java/module-info.java
sed -i '/^[[:space:]]*com.zaxxer.hikari.hibernate,/d' pom.xml
%endif

%mvn_file : %name

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%doc CHANGES LICENSE

%changelog
* Mon Nov 16 2026 Ivan Khanas <xeno@altlinux.org> 7.1.0-alt1
- New version.

* Sat May 25 2019 Igor Vlasenko <viy@altlinux.ru> 2.4.3-alt1_3jpp8
- new version

* Mon Feb 04 2019 Igor Vlasenko <viy@altlinux.ru> 2.4.3-alt1_2jpp8
- java update

* Tue May 08 2018 Igor Vlasenko <viy@altlinux.ru> 2.4.3-alt1_1jpp8
- java update

* Tue Nov 07 2017 Igor Vlasenko <viy@altlinux.ru> 2.4.0-alt2_2jpp8
- fixed build

* Sun Oct 22 2017 Igor Vlasenko <viy@altlinux.ru> 2.4.0-alt1_2jpp8
- new jpp release

* Mon Dec 19 2016 Igor Vlasenko <viy@altlinux.ru> 2.4.0-alt1_1jpp8
- new version

