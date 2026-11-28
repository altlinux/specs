%define _unpackaged_files_terminate_build 1

Name: apache-opennlp
Version: 3.0.0
Release: alt1

Summary: Apache OpenNLP Maven parent POMs
License: Apache-2.0
Group: Development/Java
URL: https://opennlp.apache.org/
VCS: https://github.com/apache/opennlp.git
Source: %name-%version.tar
Patch0: 0001-Keep-the-empty-destination-case-named-with-JUnit-5.patch
Patch1: 0002-Isolate-date-recognition-tests-that-download-a-model.patch
Patch2: 0003-Preserve-chunker-features-for-legacy-models.patch
Patch3: 0004-Use-ClassGraph-4-for-classpath-model-discovery.patch
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(de.thetaphi:forbiddenapis)
BuildRequires: mvn(io.github.classgraph:classgraph)
BuildRequires: mvn(org.apache:apache:pom:)
BuildRequires: mvn(org.apache.commons:commons-secure-xml)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.slf4j:slf4j-api:2)

%description
Apache OpenNLP is a Java toolkit for natural language processing. This
package provides the Maven parent POMs for its runtime and model backends.

%package api
Summary: Apache OpenNLP public APIs
Group: Development/Java
%description api
Interfaces and common types for Apache OpenNLP applications and models.

%package runtime
Summary: Apache OpenNLP runtime
Group: Development/Java
License: Apache-2.0 AND BSD-3-Clause AND MIT AND Unicode-3.0
%description runtime
Natural language processing algorithms for tokenization, part-of-speech
tagging, chunking and related tasks.

%package formats
Summary: Apache OpenNLP data formats
Group: Development/Java
%description formats
Readers for annotated training and evaluation data in Apache OpenNLP.

%package model-resolver
Summary: Apache OpenNLP classpath model discovery
Group: Development/Java
%description model-resolver
Find and load Apache OpenNLP models from the classpath or directories.

%package ml-commons
Summary: Apache OpenNLP machine learning utilities
Group: Development/Java
%description ml-commons
Common utilities for Apache OpenNLP machine learning backends.

%package ml-maxent
Summary: Apache OpenNLP maximum entropy backend
Group: Development/Java
%description ml-maxent
Maximum entropy model training and inference for Apache OpenNLP.

%package ml-bayes
Summary: Apache OpenNLP Naive Bayes backend
Group: Development/Java
%description ml-bayes
Naive Bayes model training and inference for Apache OpenNLP.

%package ml-perceptron
Summary: Apache OpenNLP perceptron backend
Group: Development/Java
%description ml-perceptron
Perceptron model training and inference for Apache OpenNLP.

%package javadoc
Summary: Apache OpenNLP API documentation
Group: Development/Documentation
%description javadoc
Java API documentation for the Apache OpenNLP runtime.

%prep
%setup
%autopatch -p1

# Build the runtime reactor and its model backends.
%pom_disable_module opennlp-distr
%pom_disable_module opennlp-docs
%pom_disable_module opennlp-extensions
%pom_disable_module opennlp-tools
%pom_disable_module opennlp-eval-tests
%pom_disable_module opennlp-cli opennlp-core
%pom_disable_module opennlp-ml-libsvm opennlp-core/opennlp-ml
%pom_disable_module opennlp-dl opennlp-core/opennlp-ml
%pom_disable_module opennlp-dl-gpu opennlp-core/opennlp-ml

# Upstream integration tests download models and calculate benchmarks.
%pom_remove_plugin :maven-failsafe-plugin
%pom_remove_plugin :maven-failsafe-plugin opennlp-core/opennlp-runtime
%pom_remove_plugin :maven-failsafe-plugin opennlp-core/opennlp-formats
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-eclipse-plugin
%pom_remove_plugin org.codehaus.mojo:license-maven-plugin
%pom_remove_plugin org.apache.rat:apache-rat-plugin

# Exit and logging test helpers are left over from the CLI split.
%pom_remove_dep com.ginsberg:junit5-system-exit opennlp-core/opennlp-runtime
%pom_remove_dep io.github.hakky54:logcaptor opennlp-core/opennlp-runtime
%pom_remove_dep io.github.hakky54:logcaptor opennlp-core/opennlp-ml
%pom_remove_dep com.ginsberg:junit5-system-exit opennlp-core/opennlp-formats
%pom_remove_dep io.github.hakky54:logcaptor opennlp-core/opennlp-formats
%pom_xpath_set -- '//pom:argLine' \
    '-Xmx2048m -DOPENNLP_DOWNLOAD_HOME=${opennlp.download.home}' \
    opennlp-core/opennlp-runtime opennlp-core/opennlp-formats

%pom_xpath_set 'pom:properties/pom:junit.version' 5.14.4

# Select the stock SLF4J 2 Maven compatibility version.
%pom_xpath_set 'pom:properties/pom:slf4j.version' 2
%pom_xpath_set 'pom:properties/pom:classgraph.version' 4.8.184

# Keep resolver tests that use local fixtures instead of external model JARs.
for model in sentdetect-en tokenizer-en pos-en langdetect; do
    %pom_remove_dep org.apache.opennlp:opennlp-models-$model \
        opennlp-core/opennlp-model-resolver
done
%pom_remove_dep org.slf4j:slf4j-simple opennlp-core/opennlp-model-resolver
surefire="//pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration"
%pom_xpath_inject "$surefire" \
    '<includes>
        <include>**/AbstractClassPathModelFinderTest.java</include>
        <include>**/AbstractClassPathModelFinderConcurrencyTest.java</include>
        <include>**/ModelFinderPathTest.java</include>
        <include>**/WildcardMatcherTest.java</include>
    </includes>' opennlp-core/opennlp-model-resolver

# These formats tests require a separate English tokenizer model.
for test in BratNameSampleStreamFactoryTest Muc6NameSampleStreamFactoryTest \
    TwentyNewsgroupSampleStreamFactoryTest; do
    %pom_xpath_inject "$surefire/pom:excludes" "<exclude>**/$test.java</exclude>" \
        opennlp-core/opennlp-formats
done

%build
%mvn_package :::javadoc: __noinstall
%mvn_package :opennlp-api:jar:tests: __noinstall
%mvn_package :opennlp
%mvn_package :opennlp-core
%mvn_package :opennlp-ml
%mvn_package :opennlp-api api
%mvn_package :opennlp-runtime runtime
%mvn_package :opennlp-formats formats
%mvn_package :opennlp-model-resolver model-resolver
%mvn_package :opennlp-ml-commons ml-commons
%mvn_package :opennlp-ml-maxent ml-maxent
%mvn_package :opennlp-ml-bayes ml-bayes
%mvn_package :opennlp-ml-perceptron ml-perceptron
%mvn_build -s -- -Dopennlp.forkCount=1 \
    -DexcludedGroups=requires-external-model

%install
%mvn_install

%files -f .mfiles

%files api -f .mfiles-api

%files runtime -f .mfiles-runtime
%doc LICENSE NOTICE

%files formats -f .mfiles-formats

%files model-resolver -f .mfiles-model-resolver

%files ml-commons -f .mfiles-ml-commons

%files ml-maxent -f .mfiles-ml-maxent

%files ml-bayes -f .mfiles-ml-bayes

%files ml-perceptron -f .mfiles-ml-perceptron

%files javadoc -f .mfiles-javadoc

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 3.0.0-alt1
- Initial build for ALT.
