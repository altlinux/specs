%define _unpackaged_files_terminate_build 1

Name: jetbrains-languagetool
Version: 6.8.28
Release: alt1

Summary: LanguageTool grammar and spelling checker for JetBrains IDEs
License: LGPL-2.1-or-later
Group: Development/Java
URL: https://github.com/JetBrains/languagetool
VCS: https://github.com/JetBrains/languagetool.git
Source: %name-%version.tar
Source1: git.properties
Patch0: 0001-Preserve-Penn-tags-with-the-OpenNLP-3-runtime.patch
Patch1: 0002-Use-the-unshaded-gRPC-Netty-transport.patch
Patch2: 0003-Use-the-Micrometer-registry-for-Prometheus-simplecli.patch
Patch3: 0004-Use-Resilience4j-2.4.0-for-remote-rules.patch
Patch4: 0005-Read-n-gram-indices-through-the-Lucene-10-API.patch
Patch5: 0006-Create-the-n-gram-test-index-with-the-current-Lucene.patch
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(com.carrotsearch:hppc)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(com.gitlab.dumonts:hunspell)
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(com.google.protobuf:protobuf-java)
BuildRequires: mvn(com.hankcs:aho-corasick-double-array-trie)
BuildRequires: mvn(com.optimaize.languagedetector:language-detector)
BuildRequires: mvn(commons-logging:commons-logging)
BuildRequires: mvn(commons-validator:commons-validator)
BuildRequires: mvn(edu.washington.cs.knowitall:openregex)
BuildRequires: mvn(edu.washington.cs.knowitall:opennlp-chunk-models)
BuildRequires: mvn(edu.washington.cs.knowitall:opennlp-postag-models)
BuildRequires: mvn(edu.washington.cs.knowitall:opennlp-tokenize-models)
BuildRequires: mvn(io.github.java-diff-utils:java-diff-utils)
BuildRequires: mvn(io.github.resilience4j:resilience4j-circuitbreaker)
BuildRequires: mvn(io.github.resilience4j:resilience4j-micrometer)
BuildRequires: mvn(io.grpc:grpc-core)
BuildRequires: mvn(io.grpc:grpc-netty)
BuildRequires: mvn(io.grpc:grpc-protobuf)
BuildRequires: mvn(io.grpc:grpc-stub)
BuildRequires: mvn(io.micrometer:micrometer-registry-prometheus-simpleclient)
BuildRequires: mvn(io.opentelemetry:opentelemetry-api)
BuildRequires: mvn(io.prometheus:simpleclient)
BuildRequires: mvn(io.prometheus:simpleclient_guava)
BuildRequires: mvn(it.unimi.dsi:fastutil-core)
BuildRequires: mvn(javax.annotation:javax.annotation-api)
BuildRequires: mvn(javax.measure:unit-api)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(net.loomchild:segment)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.apache.commons:commons-pool2)
BuildRequires: mvn(org.apache.commons:commons-text)
BuildRequires: mvn(org.apache.lucene:lucene-backward-codecs)
BuildRequires: mvn(org.apache.lucene:lucene-core)
BuildRequires: mvn(org.apache.opennlp:opennlp-runtime)
BuildRequires: mvn(org.awaitility:awaitility)
BuildRequires: mvn(org.carrot2:morfologik-fsa)
BuildRequires: mvn(org.carrot2:morfologik-fsa-builders)
BuildRequires: mvn(org.carrot2:morfologik-speller)
BuildRequires: mvn(org.carrot2:morfologik-stemming)
BuildRequires: mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(org.json:json)
BuildRequires: mvn(org.languagetool:english-pos-dict)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.projectlombok:lombok)
BuildRequires: mvn(org.slf4j:slf4j-api:2)
BuildRequires: mvn(tech.units:indriya)

%define enmodule languagetool-language-modules/en

%description
Maven parent POM for the JetBrains LanguageTool libraries.

%package core
Summary: Core grammar and spelling checker
Group: Development/Java
%description core
Language analysis and grammar checking for the JetBrains LanguageTool fork.

%package language-en
Summary: English grammar and spelling rules
Group: Development/Java
%description language-en
English rules and language resources for the JetBrains LanguageTool fork.

%prep
%setup
%autopatch -p1

# Build the two modules published by JetBrains for IntelliJ Platform.
%pom_xpath_remove "pom:modules/pom:module[. != 'languagetool-core' \
    and . != '%enmodule']"
%pom_xpath_set '/pom:project/pom:version' %version
%pom_xpath_set 'pom:properties/pom:revision' %version
%pom_xpath_set "pom:dependencyManagement/pom:dependencies/pom:dependency\
    [pom:groupId='org.jetbrains.intellij.deps.languagetool'\
    and pom:artifactId='languagetool-core']/pom:version" %version
%pom_xpath_set '/pom:project/pom:parent/pom:version' %version \
    languagetool-core %enmodule
%pom_xpath_set 'pom:properties/pom:maven.compiler.source' 21
%pom_xpath_set 'pom:properties/pom:maven.compiler.target' 21
%pom_xpath_set 'pom:properties/pom:io.grpc.version' 1.85.1
%pom_xpath_set 'pom:properties/pom:org.slf4j.version' 2
%pom_add_dep 'io.grpc:grpc-core:${io.grpc.version}' languagetool-core

%pom_xpath_set -- "//pom:plugin[pom:artifactId='maven-surefire-plugin']\
    /pom:configuration/pom:argLine" '-Xms256m -Xmx2048m'

%pom_remove_dep javax.activation:javax.activation-api languagetool-core
%pom_remove_dep javax.xml.bind:jaxb-api languagetool-core
%pom_remove_dep org.glassfish.jaxb:jaxb-runtime languagetool-core
%pom_remove_dep io.opentelemetry:opentelemetry-semconv languagetool-core
%pom_remove_dep io.opentelemetry:opentelemetry-bom
%pom_add_dep_mgmt io.opentelemetry:opentelemetry-api:1.68.0

%pom_remove_plugin org.owasp:dependency-check-maven
%pom_remove_plugin com.github.ekryd.sortpom:sortpom-maven-plugin

# The generated protobuf stubs are part of the release source.
%pom_xpath_remove 'pom:build/pom:extensions' languagetool-core

# The release resource supplies metadata in a Gear source export.
%pom_xpath_remove "pom:profiles/pom:profile[pom:id='jdk17']" languagetool-core
install -pm644 %SOURCE1 languagetool-core/src/main/resources/git.properties
%pom_xpath_set '//pom:manifestEntries/pom:Implementation-Date' \
    '${project.build.outputTimestamp}' languagetool-core

%build
%mvn_package :::tests: __noinstall
%mvn_package :languagetool-parent
%mvn_package :languagetool-core core
%mvn_package :language-en language-en
%mvn_build -s -j -- -Dproject.build.outputTimestamp=2026-07-06T09:23:07Z

%install
%mvn_install

%files -f .mfiles

%files core -f .mfiles-core
%doc COPYING.txt

%files language-en -f .mfiles-language-en

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 6.8.28-alt1
- Initial build for ALT.
