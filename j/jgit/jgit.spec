# see https://bugzilla.altlinux.org/show_bug.cgi?id=10382
%define _localstatedir %{_var}
%global gittag 7.8.1.202611041320-r
%global gitcommittime 2026-11-04T13:22:32Z
%global gitcommitbuild 202611041322
%global gitremote https://github.com/eclipse-jgit/jgit.git

Name:           jgit
Version:        7.8.1
Release:        alt1

Summary:        A pure java implementation of git

# We don't ship the EPL-licensed Eclipse features in this package
License:        BSD-3-Clause
Group:          Development/Java
URL:            https://www.eclipse.org/jgit/
VCS:            %{gitremote}

Source0:        jgit-%{gittag}.tar.xz
Source44:       import.info
Source45:       upstream-revision

# Set the correct classpath for the command line tools
Patch0: 0001-Ensure-the-correct-classpath-is-set-for-the-jgit-com.patch
Patch1: jgit-httpclient5.patch
Patch2: jgit-autonomous-repositories.patch
Patch3: jgit-httpclient5-tests.patch
Patch4: jgit-httpclient5-request-semantics.patch
Patch5: jgit-sftp-timeout-nanos.patch
Patch6: jgit-test-prune-restore.patch
Patch7: jgit-test-lfs-gc.patch
Patch8: jgit-test-merge-index-stat.patch
Patch9: jgit-test-archive-data.patch
Patch10: jgit-test-request-completion.patch
Patch11: jgit-test-concurrent-ref-create.patch

BuildArch: noarch

BuildRequires:  rpm-macros-java
BuildRequires:  jpackage-default
BuildRequires:  java-17-openjdk-devel
BuildRequires:  git-core
BuildRequires:  maven-local
BuildRequires:  mvn(args4j:args4j)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.googlecode.javaewah:JavaEWAH)
BuildRequires:  mvn(com.jcraft:jsch)
BuildRequires:  mvn(com.jcraft:jzlib)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.i2p.crypto:eddsa)
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(net.java.dev.jna:jna-platform)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.httpcomponents.client5:httpclient5)
BuildRequires:  mvn(org.apache.httpcomponents.core5:httpcore5)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-surefire-report-plugin)
BuildRequires:  mvn(org.apache.sshd:sshd-osgi) >= 2.6.0
BuildRequires:  mvn(org.apache.sshd:sshd-sftp) >= 2.6.0
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.bouncycastle:bcpg-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcutil-jdk18on)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.jetty.ee11:jetty-ee11-servlet)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util)
BuildRequires:  mvn(org.eclipse.jetty:jetty-http)
BuildRequires:  mvn(org.eclipse.jetty:jetty-io)
BuildRequires:  mvn(org.eclipse.jetty:jetty-session)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.jacoco:jacoco-maven-plugin)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.openjdk.jmh:jmh-core)
BuildRequires:  mvn(org.openjdk.jmh:jmh-generator-annprocess)
BuildRequires:  mvn(org.osgi:osgi.core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  mvn(org.tukaani:xz)

%description
A pure Java implementation of the Git version control system and command
line interface.

%package javadoc
Group: Development/Java
Summary:        API documentation for %{name}
BuildArch: noarch

%description javadoc
%{summary}.

%prep
%setup -n jgit-%{gittag} -q
%autopatch -p1

# Disable "errorprone" compiler that is not available in distro
%pom_xpath_remove "pom:configuration/pom:annotationProcessorPaths"
%pom_xpath_remove "pom:configuration/pom:compilerArgs"

# Keep the JMH annotation processor and use the packaged dependencies.
compiler="pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']"
%pom_xpath_remove "$compiler/pom:configuration/pom:compilerArgs" \
  org.eclipse.jgit.benchmarks
%pom_xpath_remove \
  "$compiler/pom:configuration/pom:annotationProcessorPaths/pom:path[pom:artifactId='error_prone_core']" \
  org.eclipse.jgit.benchmarks
%pom_remove_plugin :maven-shade-plugin org.eclipse.jgit.benchmarks

# Exercise the LFS server with the system Apache HttpClient 5.
%pom_change_dep org.apache.httpcomponents:httpclient \
  org.apache.httpcomponents.client5:httpclient5 \
  org.eclipse.jgit.lfs.server.test

# Use newer Felix dep
%pom_change_dep -r org.osgi:org.osgi.core org.osgi:osgi.core:\${osgi-core-version}:provided

# Remove unnecessary plugins for RPM builds
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :japicmp-maven-plugin

# Generate release metadata from the exported tag in the offline build.
%pom_remove_plugin :git-commit-id-maven-plugin
%pom_remove_plugin :gmavenplus-plugin
%pom_remove_plugin :license-tool-plugin
%pom_remove_plugin :cyclonedx-maven-plugin

# Keep API documentation independent of the online Java documentation.
%pom_xpath_remove \
  "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-javadoc-plugin']/pom:configuration/pom:links"

# XMvn does not fill the JaCoCo argument used by upstream test forks.
find . -name pom.xml -exec sed -i 's/@{argLine}//g' {} +

# Bound the Maven reactor on the build farm.
sed -i 's/^-T1C$/-T3/' .mvn/maven.config

# Don't attach shell script artifact
%pom_remove_plugin org.codehaus.mojo:build-helper-maven-plugin org.eclipse.jgit.pgm

# Don't have spring-boot
%pom_remove_plugin :spring-boot-maven-plugin org.eclipse.jgit.pgm
%pom_xpath_remove "pom:plugins/pom:plugin/pom:executions/pom:execution[pom:id='create_jgit']" org.eclipse.jgit.pgm
sed -i -e 's/org\.springframework\.boot\.loader\.launch\.JarLauncher/org.eclipse.jgit.pgm.Main/' \
  org.eclipse.jgit.pgm/jgit.sh


# Keep the exercised test and benchmark modules out of the runtime RPM.
%mvn_package 'org.eclipse.jgit:*.test' __noinstall
%mvn_package 'org.eclipse.jgit:org.eclipse.jgit.junit*' __noinstall
%mvn_package :org.eclipse.jgit.benchmarks __noinstall
%mvn_package :org.eclipse.jgit.coverage __noinstall

%build
%mvn_build -- -Pjavac -Dtest-fork-count=2 \
  -Dcommit.time.iso=%{gitcommittime} \
  -Dcommit.time.version=%{gitcommitbuild} \
  -Dgit.commit.id="$(cat %SOURCE45)" \
  -Dgit.commit.time=%{gitcommittime} \
  -Dgit.commit.id.describe=v%{gittag} \
  -Dgit.tags=v%{gittag} \
  -Dgit.remote.origin.url=%{gitremote}

%install
%mvn_install

# Install CLI invoker script
install -dm 755 %{buildroot}%{_bindir}
install -m 755 org.eclipse.jgit.pgm/jgit.sh %{buildroot}%{_bindir}/jgit

# Ant task configuration
install -dm 755 %{buildroot}%{_sysconfdir}/ant.d
cat > %{buildroot}%{_sysconfdir}/ant.d/jgit <<EOF
jgit/org.eclipse.jgit jgit/org.eclipse.jgit.ant slf4j/slf4j-api slf4j/slf4j-simple jzlib jsch commons-compress xz-java javaewah httpcomponents5/httpcore5 httpcomponents5/httpcore5-h2 httpcomponents5/httpclient5 commons-logging commons-codec eddsa apache-sshd/sshd-osgi apache-sshd/sshd-sftp
EOF

%files -f .mfiles
%doc --no-dereference LICENSE
%{_bindir}/jgit
%config(noreplace) %{_sysconfdir}/ant.d/jgit

%files javadoc -f .mfiles-javadoc

%changelog
* Wed Dec 02 2026 Ivan Khanas <xeno@altlinux.org> 7.8.1-alt1
- New version.
- Build the Apache SSH agent module from upstream sources.
- Use system HttpClient 5 and Apache MINA SSHD.
- Support isolated repository configuration.

* Thu Jul 02 2026 Evgeniy Serov <scala@altlinux.org> 5.11.0-alt3
- Fixed FTBFS: use Jetty 9 compat artifacts.

* Wed Mar 04 2026 Sergey Gvozdetskiy <serjigva@altlinux.org> 5.11.0-alt2
- fixed FTBFS (thx openSUSE Tumbleweed):
  + added patch to fix BouncyCastle-based GPG support
  + added patch to fix JGitClientSession
- security fixes:
  + CVE-2023-4759: remote code execution
  + CVE-2025-4949: XML External Entity (XXE) attack

* Thu Jun 10 2021 Igor Vlasenko <viy@altlinux.org> 5.11.0-alt1_1jpp11
- new version

* Tue Jun 01 2021 Igor Vlasenko <viy@altlinux.org> 5.8.1-alt1_1jpp11
- new version

* Fri Oct 09 2020 Igor Vlasenko <viy@altlinux.ru> 5.6.0-alt0.1jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies

* Thu Dec 15 2016 Igor Vlasenko <viy@altlinux.ru> 4.3.0-alt0.1jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies

* Sat Jan 23 2016 Igor Vlasenko <viy@altlinux.ru> 4.1.0-alt0.1jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies

