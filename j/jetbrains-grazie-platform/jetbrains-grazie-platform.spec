%define _unpackaged_files_terminate_build 1

Name: jetbrains-grazie-platform
Version: 0.8.269
Release: alt1

Summary: Grazie Platform JVM libraries for JetBrains IDEs
License: Unknown
Group: Development/Java
URL: https://packages.jetbrains.team/maven/p/grazi/grazie-platform-public

Source: %name-%version.tar
Source1: build.gradle
Source2: settings.gradle
Source3: module-names.properties
Patch0: 0001-Use-JSON-text-with-Networknt-3-schema-validation.patch
Patch1: 0002-Declare-the-text-model-used-by-NER-annotations.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-serialization-compiler-plugin-embeddable)
BuildRequires: mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires: mvn(com.networknt:json-schema-validator)
BuildRequires: mvn(io.github.oshai:kotlin-logging-jvm)
BuildRequires: mvn(io.ktor:ktor-client-cio-jvm)
BuildRequires: mvn(io.ktor:ktor-client-core-jvm)
BuildRequires: mvn(io.ktor:ktor-client-logging-jvm)
BuildRequires: mvn(it.unimi.dsi:fastutil-core)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-datetime-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-cbor-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-core-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-json-jvm)
BuildRequires: mvn(org.jetbrains:annotations)

%description
Shared Grazie text and service models, utilities and API clients used by
JetBrains IDEs.

%package api-gateway-api
Summary: Grazie api gateway api
Group: Development/Java

%description api-gateway-api
Api gateway api from the Grazie Platform JVM libraries.

%package api-gateway-client
Summary: Grazie api gateway client
Group: Development/Java

%description api-gateway-client
Api gateway client from the Grazie Platform JVM libraries.

%package auth-model
Summary: Grazie auth model
Group: Development/Java

%description auth-model
Auth model from the Grazie Platform JVM libraries.

%package gec-agg-model-public
Summary: Grazie gec agg model public
Group: Development/Java

%description gec-agg-model-public
Gec agg model public from the Grazie Platform JVM libraries.

%package auth-product-model
Summary: Grazie auth product model
Group: Development/Java

%description auth-product-model
Auth product model from the Grazie Platform JVM libraries.

%package client-attribute
Summary: Grazie client attribute
Group: Development/Java

%description client-attribute
Client attribute from the Grazie Platform JVM libraries.

%package client-cbor
Summary: Grazie client cbor
Group: Development/Java

%description client-cbor
Client cbor from the Grazie Platform JVM libraries.

%package client-common
Summary: Grazie client common
Group: Development/Java

%description client-common
Client common from the Grazie Platform JVM libraries.

%package client-ktor
Summary: Grazie client ktor
Group: Development/Java

%description client-ktor
Client ktor from the Grazie Platform JVM libraries.

%package indexing-provider-api
Summary: Grazie indexing provider api
Group: Development/Java

%description indexing-provider-api
Indexing provider api from the Grazie Platform JVM libraries.

%package indexing-server-api
Summary: Grazie indexing server api
Group: Development/Java

%description indexing-server-api
Indexing server api from the Grazie Platform JVM libraries.

%package llm-agg-api-model
Summary: Grazie llm agg api model
Group: Development/Java

%description llm-agg-api-model
Llm agg api model from the Grazie Platform JVM libraries.

%package model-auth
Summary: Grazie model auth
Group: Development/Java

%description model-auth
Model auth from the Grazie Platform JVM libraries.

%package model-cloud
Summary: Grazie model cloud
Group: Development/Java

%description model-cloud
Model cloud from the Grazie Platform JVM libraries.

%package model-common
Summary: Grazie model common
Group: Development/Java

%description model-common
Model common from the Grazie Platform JVM libraries.

%package model-emb
Summary: Grazie model emb
Group: Development/Java

%description model-emb
Model emb from the Grazie Platform JVM libraries.

%package model-feedback
Summary: Grazie model feedback
Group: Development/Java

%description model-feedback
Model feedback from the Grazie Platform JVM libraries.

%package model-gateway
Summary: Grazie model gateway
Group: Development/Java

%description model-gateway
Model gateway from the Grazie Platform JVM libraries.

%package model-gec
Summary: Grazie model gec
Group: Development/Java

%description model-gec
Model gec from the Grazie Platform JVM libraries.

%package model-indexing
Summary: Grazie model indexing
Group: Development/Java

%description model-indexing
Model indexing from the Grazie Platform JVM libraries.

%package model-jet
Summary: Grazie model jet
Group: Development/Java

%description model-jet
Model jet from the Grazie Platform JVM libraries.

%package model-license
Summary: Grazie model license
Group: Development/Java

%description model-license
Model license from the Grazie Platform JVM libraries.

%package model-llm
Summary: Grazie model llm
Group: Development/Java

%description model-llm
Model llm from the Grazie Platform JVM libraries.

%package model-ner
Summary: Grazie model ner
Group: Development/Java

%description model-ner
Model ner from the Grazie Platform JVM libraries.

%package model-nlc
Summary: Grazie model nlc
Group: Development/Java

%description model-nlc
Model nlc from the Grazie Platform JVM libraries.

%package model-nlp
Summary: Grazie model nlp
Group: Development/Java

%description model-nlp
Model nlp from the Grazie Platform JVM libraries.

%package model-nmt
Summary: Grazie model nmt
Group: Development/Java

%description model-nmt
Model nmt from the Grazie Platform JVM libraries.

%package model-qa
Summary: Grazie model qa
Group: Development/Java

%description model-qa
Model qa from the Grazie Platform JVM libraries.

%package model-quota
Summary: Grazie model quota
Group: Development/Java

%description model-quota
Model quota from the Grazie Platform JVM libraries.

%package model-task
Summary: Grazie model task
Group: Development/Java

%description model-task
Model task from the Grazie Platform JVM libraries.

%package model-text
Summary: Grazie model text
Group: Development/Java

%description model-text
Model text from the Grazie Platform JVM libraries.

%package swagger-annotations
Summary: Grazie swagger annotations
Group: Development/Java

%description swagger-annotations
Swagger annotations from the Grazie Platform JVM libraries.

%package nlp-common
Summary: Grazie nlp common
Group: Development/Java

%description nlp-common
Nlp common from the Grazie Platform JVM libraries.

%package nlp-langs
Summary: Grazie nlp langs
Group: Development/Java

%description nlp-langs
Nlp langs from the Grazie Platform JVM libraries.

%package nlp-phonetics
Summary: Grazie nlp phonetics
Group: Development/Java

%description nlp-phonetics
Nlp phonetics from the Grazie Platform JVM libraries.

%package nlp-similarity
Summary: Grazie nlp similarity
Group: Development/Java

%description nlp-similarity
Nlp similarity from the Grazie Platform JVM libraries.

%package tasks-library-api
Summary: Grazie tasks library api
Group: Development/Java

%description tasks-library-api
Tasks library api from the Grazie Platform JVM libraries.

%package tasks-library-model
Summary: Grazie tasks library model
Group: Development/Java

%description tasks-library-model
Tasks library model from the Grazie Platform JVM libraries.

%package tasks-provider-task-schema
Summary: Grazie tasks provider task schema
Group: Development/Java

%description tasks-provider-task-schema
Tasks provider task schema from the Grazie Platform JVM libraries.

%package tasks-provider-jet-completion-model
Summary: Grazie tasks provider jet completion model
Group: Development/Java

%description tasks-provider-jet-completion-model
Tasks provider jet completion model from the Grazie Platform JVM libraries.

%package tasks-provider-proxy-model
Summary: Grazie tasks provider proxy model
Group: Development/Java

%description tasks-provider-proxy-model
Tasks provider proxy model from the Grazie Platform JVM libraries.

%package user-cfg-model
Summary: Grazie user cfg model
Group: Development/Java

%description user-cfg-model
User cfg model from the Grazie Platform JVM libraries.

%package user-strg-model
Summary: Grazie user strg model
Group: Development/Java

%description user-strg-model
User strg model from the Grazie Platform JVM libraries.

%package utils-cbor
Summary: Grazie utils cbor
Group: Development/Java

%description utils-cbor
Utils cbor from the Grazie Platform JVM libraries.

%package utils-jwt
Summary: Grazie utils jwt
Group: Development/Java

%description utils-jwt
Utils jwt from the Grazie Platform JVM libraries.

%package utils-ktor
Summary: Grazie utils ktor
Group: Development/Java

%description utils-ktor
Utils ktor from the Grazie Platform JVM libraries.

%package utils-multiplatform
Summary: Grazie utils multiplatform
Group: Development/Java

%description utils-multiplatform
Utils multiplatform from the Grazie Platform JVM libraries.

%prep
%setup
%autopatch -p1
install -m 0644 %SOURCE1 %SOURCE2 %SOURCE3 .

%build
%gradle_publish -Dorg.gradle.java.home=%_jvmdir/java-21-openjdk

%install
%mvn_package ai.grazie.api:api-gateway-api-jvm api-gateway-api
%mvn_package ai.grazie.api:api-gateway-client-jvm api-gateway-client
%mvn_package ai.grazie.auth:auth-model-jvm auth-model
%mvn_package ai.grazie.auth:gec-agg-model-public-jvm gec-agg-model-public
%mvn_package ai.grazie.auth.product:auth-product-model-jvm auth-product-model
%mvn_package ai.grazie.client:client-attribute-jvm client-attribute
%mvn_package ai.grazie.client:client-cbor-jvm client-cbor
%mvn_package ai.grazie.client:client-common-jvm client-common
%mvn_package ai.grazie.client:client-ktor-jvm client-ktor
%mvn_package ai.grazie.indexing:indexing-provider-api-jvm indexing-provider-api
%mvn_package ai.grazie.indexing:indexing-server-api-jvm indexing-server-api
%mvn_package ai.grazie.llm:llm-agg-api-model-jvm llm-agg-api-model
%mvn_package ai.grazie.model:model-auth-jvm model-auth
%mvn_package ai.grazie.model:model-cloud-jvm model-cloud
%mvn_package ai.grazie.model:model-common-jvm model-common
%mvn_package ai.grazie.model:model-emb-jvm model-emb
%mvn_package ai.grazie.model:model-feedback-jvm model-feedback
%mvn_package ai.grazie.model:model-gateway-jvm model-gateway
%mvn_package ai.grazie.model:model-gec-jvm model-gec
%mvn_package ai.grazie.model:model-indexing-jvm model-indexing
%mvn_package ai.grazie.model:model-jet-jvm model-jet
%mvn_package ai.grazie.model:model-license-jvm model-license
%mvn_package ai.grazie.model:model-llm-jvm model-llm
%mvn_package ai.grazie.model:model-ner-jvm model-ner
%mvn_package ai.grazie.model:model-nlc-jvm model-nlc
%mvn_package ai.grazie.model:model-nlp-jvm model-nlp
%mvn_package ai.grazie.model:model-nmt-jvm model-nmt
%mvn_package ai.grazie.model:model-qa-jvm model-qa
%mvn_package ai.grazie.model:model-quota-jvm model-quota
%mvn_package ai.grazie.model:model-task-jvm model-task
%mvn_package ai.grazie.model:model-text-jvm model-text
%mvn_package ai.grazie.model:swagger-annotations-jvm swagger-annotations
%mvn_package ai.grazie.nlp:nlp-common-jvm nlp-common
%mvn_package ai.grazie.nlp:nlp-langs-jvm nlp-langs
%mvn_package ai.grazie.nlp:nlp-phonetics-jvm nlp-phonetics
%mvn_package ai.grazie.nlp:nlp-similarity-jvm nlp-similarity
%mvn_package ai.grazie.tasks-library:tasks-library-api-jvm tasks-library-api
%mvn_package ai.grazie.tasks-library:tasks-library-model-jvm tasks-library-model
%mvn_package ai.grazie.tasks.provider:tasks-provider-task-schema \
    tasks-provider-task-schema
%mvn_package ai.grazie.tasks.provider.model:tasks-provider-jet-completion-model-jvm \
    tasks-provider-jet-completion-model
%mvn_package ai.grazie.tasks.provider.model:tasks-provider-proxy-model-jvm \
    tasks-provider-proxy-model
%mvn_package ai.grazie.user.cfg:user-cfg-model-jvm user-cfg-model
%mvn_package ai.grazie.user.strg:user-strg-model-jvm user-strg-model
%mvn_package ai.grazie.utils:utils-cbor-jvm utils-cbor
%mvn_package ai.grazie.utils:utils-jwt-jvm utils-jwt
%mvn_package ai.grazie.utils:utils-ktor-jvm utils-ktor
%mvn_package ai.grazie.utils:utils-multiplatform-jvm utils-multiplatform
%gradle_register
%gradle_install

%files -f .mfiles

%files api-gateway-api -f .mfiles-api-gateway-api

%files api-gateway-client -f .mfiles-api-gateway-client

%files auth-model -f .mfiles-auth-model

%files gec-agg-model-public -f .mfiles-gec-agg-model-public

%files auth-product-model -f .mfiles-auth-product-model

%files client-attribute -f .mfiles-client-attribute

%files client-cbor -f .mfiles-client-cbor

%files client-common -f .mfiles-client-common

%files client-ktor -f .mfiles-client-ktor

%files indexing-provider-api -f .mfiles-indexing-provider-api

%files indexing-server-api -f .mfiles-indexing-server-api

%files llm-agg-api-model -f .mfiles-llm-agg-api-model

%files model-auth -f .mfiles-model-auth

%files model-cloud -f .mfiles-model-cloud

%files model-common -f .mfiles-model-common

%files model-emb -f .mfiles-model-emb

%files model-feedback -f .mfiles-model-feedback

%files model-gateway -f .mfiles-model-gateway

%files model-gec -f .mfiles-model-gec

%files model-indexing -f .mfiles-model-indexing

%files model-jet -f .mfiles-model-jet

%files model-license -f .mfiles-model-license

%files model-llm -f .mfiles-model-llm

%files model-ner -f .mfiles-model-ner

%files model-nlc -f .mfiles-model-nlc

%files model-nlp -f .mfiles-model-nlp

%files model-nmt -f .mfiles-model-nmt

%files model-qa -f .mfiles-model-qa

%files model-quota -f .mfiles-model-quota

%files model-task -f .mfiles-model-task

%files model-text -f .mfiles-model-text

%files swagger-annotations -f .mfiles-swagger-annotations

%files nlp-common -f .mfiles-nlp-common

%files nlp-langs -f .mfiles-nlp-langs

%files nlp-phonetics -f .mfiles-nlp-phonetics

%files nlp-similarity -f .mfiles-nlp-similarity

%files tasks-library-api -f .mfiles-tasks-library-api

%files tasks-library-model -f .mfiles-tasks-library-model

%files tasks-provider-task-schema -f .mfiles-tasks-provider-task-schema

%files tasks-provider-jet-completion-model -f .mfiles-tasks-provider-jet-completion-model

%files tasks-provider-proxy-model -f .mfiles-tasks-provider-proxy-model

%files user-cfg-model -f .mfiles-user-cfg-model

%files user-strg-model -f .mfiles-user-strg-model

%files utils-cbor -f .mfiles-utils-cbor

%files utils-jwt -f .mfiles-utils-jwt

%files utils-ktor -f .mfiles-utils-ktor

%files utils-multiplatform -f .mfiles-utils-multiplatform

%changelog
* Mon Nov 30 2026 Ivan Khanas <xeno@altlinux.org> 0.8.269-alt1
- Initial build for ALT.
