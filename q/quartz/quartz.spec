%define _unpackaged_files_terminate_build 1

Name: quartz
Version: 2.5.2
Release: alt1

Summary: Enterprise Job Scheduler for Java
License: Apache-2.0
Group: Development/Java
Url: https://www.quartz-scheduler.org/
Vcs: https://github.com/quartz-scheduler/quartz.git

Source: %name-%version.tar
Patch: %name-system.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: biz-aQute-bnd-gradle-plugins
BuildRequires: runawfe-jboss
BuildRequires: mvn(org.slf4j:slf4j-api:2)
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(com.mchange:c3p0)
BuildRequires: mvn(com.zaxxer:HikariCP)
BuildRequires: mvn(org.apache.geronimo.specs:geronimo-commonj_1.1_spec)
BuildRequires: mvn(org.glassfish.corba:glassfish-corba-omgapi)
BuildRequires: mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires: mvn(jakarta.transaction:jakarta.transaction-api)
BuildRequires: jakarta-servlet
BuildRequires: mvn(jakarta.jms:jakarta.jms-api)
BuildRequires: mvn(jakarta.mail:jakarta.mail-api)
BuildRequires: mvn(jakarta.ejb:jakarta.ejb-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(org.hamcrest:hamcrest-library)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.ow2.asm:asm)
BuildRequires: mvn(commons-io:commons-io)

%description
Quartz schedules simple and complex jobs in standalone Java applications
and enterprise servers. This package includes the scheduler, persistence
and server integrations, and all upstream ready to use jobs.

%package javadoc
Summary: Javadoc for %name
Group: Development/Java

%description javadoc
API documentation for the Quartz scheduler and ready to use jobs.

%prep
%setup
%patch -p1

%build
%gradle_publish

%install
%gradle_register --artifacts=quartz-
%gradle_register_javadoc --artifacts=quartz-
%gradle_install

%check
%gradle_check

%files -f .mfiles
%doc LICENSE.txt docs

%files javadoc -f .mfiles-javadoc
%doc LICENSE.txt

%changelog
* Mon Nov 16 2026 Ivan Khanas <xeno@altlinux.org> 2.5.2-alt1
- New version.
