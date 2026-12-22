%define _unpackaged_files_terminate_build 1
%{!?bootstrap:%global bootstrap 1}

Name: apache-commons-vfs
Version: 2.10.0
Release: alt1

Summary: Commons Virtual File System
License: Apache-2.0
Group: Development/Java
URL: https://commons.apache.org/proper/commons-vfs/
VCS: https://github.com/apache/commons-vfs.git

Source: commons-vfs-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: apache-parent
BuildRequires: apache-commons-parent
BuildRequires: maven-plugin-bundle
BuildRequires: maven-antrun-plugin
BuildRequires: maven-plugin-build-helper
BuildRequires: ant
BuildRequires: apache-commons-logging
BuildRequires: apache-commons-net
BuildRequires: apache-commons-compress
BuildRequires: apache-commons-collections4
BuildRequires: apache-commons-httpclient
BuildRequires: httpcomponents-client
BuildRequires: httpcomponents-core
BuildRequires: httpcomponents-client5
BuildRequires: httpcomponents-core5
BuildRequires: apache-commons-lang3
BuildRequires: apache-commons-io
BuildRequires: jsch
BuildRequires: junit5
BuildRequires: junit
BuildRequires: mockito
BuildRequires: slf4j
BuildRequires: jcl-over-slf4j
BuildRequires: log4j
BuildRequires: log4j-slf4j
BuildRequires: jmh

BuildArch: noarch
Provides: %{name}2 = %version-%release

%description
Commons VFS provides a uniform API for local, archive and remote file systems.

%package ant
Summary: Apache Ant tasks for Commons VFS
Group: Development/Java

%description ant
Upstream Ant tasks for Commons VFS.

%package examples
Summary: Commons VFS examples and command-line shell
Group: Development/Java

%description examples
Upstream example applications and the VFS command-line shell.

%prep
%setup -q -n commons-vfs-%version
%pom_xpath_set pom:parent/pom:version 107
%pom_xpath_inject pom:properties '<remoteresources.skip>true</remoteresources.skip>'
%pom_xpath_set pom:properties/pom:jacoco.skip true
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :japicmp-maven-plugin
%pom_remove_plugin :japicmp-maven-plugin commons-vfs2-ant
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_dep org.apache.logging.log4j:log4j-bom
%pom_xpath_set pom:properties/pom:log4j2.version 2.25.4
%pom_xpath_inject pom:dependencyManagement/pom:dependencies '<dependency><groupId>org.apache.logging.log4j</groupId><artifactId>log4j-core</artifactId><version>${log4j2.version}</version></dependency><dependency><groupId>org.apache.logging.log4j</groupId><artifactId>log4j-slf4j-impl</artifactId><version>${log4j2.version}</version></dependency>'
# The Hadoop and Jackrabbit providers are unavailable in Sisyphus.
%pom_disable_module commons-vfs2-hdfs
%pom_disable_module commons-vfs2-jackrabbit1
%pom_disable_module commons-vfs2-jackrabbit2
%pom_disable_module commons-vfs2-distribution
%pom_remove_dep :commons-vfs2-hdfs commons-vfs2-bom
%pom_remove_dep :commons-vfs2-jackrabbit1 commons-vfs2-bom
%pom_remove_dep :commons-vfs2-jackrabbit2 commons-vfs2-bom

%pom_remove_dep org.apache.ftpserver:ftpserver-core commons-vfs2
%pom_remove_dep org.apache.sshd:sshd-core commons-vfs2
%pom_remove_dep org.bouncycastle:bcprov-jdk16 commons-vfs2
%pom_remove_dep org.apache.logging.log4j:log4j-slf4j2-impl commons-vfs2
%pom_xpath_inject 'pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-surefire-plugin"]/pom:configuration/pom:excludes' '<exclude>**/HttpGetContentInfoFunctionalTest.java</exclude><exclude>**/Http4GetContentInfoTest.java</exclude><exclude>**/Http4sGetContentInfoTest.java</exclude><exclude>**/Http5GetContentInfoTest.java</exclude><exclude>**/Http5sGetContentInfoTest.java</exclude><exclude>**/HttpsGetContentInfoFunctionalTest.java</exclude>' commons-vfs2
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/RunTest.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/ftp/FtpProviderIPv6TestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/ftp/FtpProviderMdtmOffTestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/ftp/FtpProviderMdtmOnRefreshTestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/ftp/FtpProviderMdtmOnTestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/ftp/FtpProviderTestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/ftp/FtpProviderUserDirTestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/ftp/MultipleConnectionTest.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/ftps/AbstractFtpsProviderTestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/ftps/FtpsMultipleConnectionTest.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/ftps/FtpsProviderExplicitTestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/ftps/FtpsProviderImplicitTestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/ftps/NoProtocolSslConfigurationProxy.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/sftp/AbstractSftpProviderTestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/sftp/SftpPermissionExceptionTestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/sftp/SftpProviderClosedExecChannelTestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/sftp/SftpProviderIPv6TestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/sftp/SftpProviderStreamProxyModeTestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/sftp/SftpProviderTestCase.java
rm commons-vfs2/src/test/java/org/apache/commons/vfs2/provider/sftp/SftpPutChannelTestCase.java

%mvn_package :commons-vfs2-project
%mvn_package :commons-vfs2
%mvn_package :commons-vfs2-bom
%mvn_package :commons-vfs2-ant:jar:tests: __noinstall
%mvn_package :commons-vfs2-ant ant
%mvn_package :commons-vfs2-examples examples
%mvn_file 'org.apache.commons:{*}' commons-vfs/@1

%build
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles
%doc LICENSE.txt NOTICE.txt

%files ant -f .mfiles-ant

%files examples -f .mfiles-examples

%changelog
* Tue Nov 17 2026 Ivan Khanas <xeno@altlinux.org> 2.10.0-alt1
- New version.

* Wed May 12 2021 Igor Vlasenko <viy@altlinux.org> 0:2.4.1-alt1_2jpp8
- new version

* Fri Oct 09 2020 Igor Vlasenko <viy@altlinux.ru> 0:2.1-alt1_16jpp8
- update

* Sat May 25 2019 Igor Vlasenko <viy@altlinux.ru> 0:2.1-alt1_14jpp8
- new version

* Tue Feb 05 2019 Igor Vlasenko <viy@altlinux.ru> 0:2.1-alt1_13jpp8
- fc29 update

* Sun Apr 15 2018 Igor Vlasenko <viy@altlinux.ru> 0:2.1-alt1_12jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 0:2.1-alt1_11jpp8
- fc27 update

* Sun Oct 22 2017 Igor Vlasenko <viy@altlinux.ru> 0:2.1-alt1_10jpp8
- new jpp release

* Fri Dec 16 2016 Igor Vlasenko <viy@altlinux.ru> 0:2.1-alt1_5jpp8
- new version

* Tue Nov 22 2016 Igor Vlasenko <viy@altlinux.ru> 0:2.0-alt4_17jpp8
- new fc release

* Wed Feb 03 2016 Igor Vlasenko <viy@altlinux.ru> 0:2.0-alt4_16jpp8
- new version

* Mon Sep 08 2014 Igor Vlasenko <viy@altlinux.ru> 0:2.0-alt4_11jpp7
- new release

* Mon Jul 28 2014 Igor Vlasenko <viy@altlinux.ru> 0:2.0-alt4_6jpp7
- new release

* Mon Jul 14 2014 Igor Vlasenko <viy@altlinux.ru> 0:2.0-alt4_4jpp7
- NMU rebuild to move poms and fragments

* Sat Sep 08 2012 Igor Vlasenko <viy@altlinux.ru> 0:2.0-alt3_4jpp7
- fc version

* Sat Sep 08 2012 Igor Vlasenko <viy@altlinux.ru> 0:2.0-alt3_0.r834424.5jpp6
- fixed jackrabbit dependency

* Mon Mar 19 2012 Igor Vlasenko <viy@altlinux.ru> 0:2.0-alt2_0.r834424.5jpp6
- fixed build with maven3

* Mon Feb 14 2011 Igor Vlasenko <viy@altlinux.ru> 0:2.0-alt1_0.r834424.5jpp6
- new version

