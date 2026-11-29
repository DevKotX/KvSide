# RunBundles

## Bundles

* ### None

    ``` text
    MyApplication/
    ├───KBuild/
    │   ├───App/
    │   │   ├───Debug/ #Builded OutPuts
    │   │   │   ├───Darwin/
    │   │   │   ├───Droid/
    │   │   │   ├───KvSide/
    │   │   │   ├───UnixLike/
    │   │   │   ├───Webside/
    │   │   │   └───Windows/
    │   │   └───Release/ #Builded OutPuts
    │   │       ├───Darwin/
    │   │       ├───Droid/
    │   │       ├───UnixLike/
    │   │       ├───Webside/
    │   │       └───Windows/
    │   ├───Cache/
    │   └───Config/
    │       ├───Builder/
    │       │   └───Libraries.toml
    │       ├───Platforms/
    │       │   ├───Darwin/
    │       │   ├───Droid/
    │       │   ├───UnixLike/
    │       │   ├───Webside/
    │       │   └───Windows/
    │       └───builder.xml
    ├───KRun/
    │   ├───.KvSide/ #Runtime OutPut
    │   │   ├───Cache/
    │   │   ├───Config/
    │   │   └───Logcat/
    │   ├───Asset/
    │   │   └───kvs.mod
    │   ├───Data/
    │   │   ├───.KvSide/
    │   │   │   ├───Widvar.yaml
    │   │   │   └───Kvside.toml
    │   │   └───kvs.mod
    │   ├───Src/
    │   │   ├───kvs.env
    │   │   └───kvs.mod
    │   └───UX/
    │       ├───kvs.env
    │       └───kvs.mod
    ├───RunBundle.ksm
    └───Tasksfile.ksm
    ```

* ### AppBasic

    ``` text
    MyApplication/
    ├───KBuild/
    │   ├───App/
    │   │   ├───Debug/ #Builded OutPuts
    │   │   │   ├───Darwin/
    │   │   │   ├───Droid/
    │   │   │   ├───KvSide/
    │   │   │   ├───UnixLike/
    │   │   │   ├───Webside/
    │   │   │   └───Windows/
    │   │   └───Release/ #Builded OutPuts
    │   │       ├───Darwin/
    │   │       ├───Droid/
    │   │       ├───UnixLike/
    │   │       ├───Webside/
    │   │       └───Windows/
    │   ├───Cache/
    │   └───Config/
    │       ├───Builder/
    │       │   └───Libraries.toml
    │       ├───Platforms/
    │       │   ├───Darwin/
    │       │   ├───Droid/
    │       │   ├───UnixLike/
    │       │   ├───Webside/
    │       │   └───Windows/
    │       └───builder.xml
    ├───KRun/
    │   ├───.KvSide/ #Runtime OutPut
    │   │   ├───Cache/
    │   │   ├───Config/
    │   │   └───Logcat/
    │   ├───Asset/
    │   │   ├───anims/
    │   │   ├───fonts/
    │   │   ├───sounds/
    │   │   ├───textures/
    │   │   │   ├───AppIcon.icnv
    │   │   │   └───StartTexture.tcnv
    │   │   └───kvs.mod
    │   ├───Data/
    │   │   ├───.KvSide/
    │   │   │   ├───Widvar.yaml
    │   │   │   └───Kvside.toml
    │   │   └───kvs.mod
    │   ├───Src/
    │   │   ├───artivities/
    │   │   │   └───Main.py
    │   │   ├───external/
    │   │   ├───modules/
    │   │   ├───kvs.env
    │   │   └───kvs.mod
    │   └───UX/
    │       ├───external/
    │       ├───layouts/
    │       │   └───index.kvs
    │       ├───modules/
    │       ├───shaders/
    │       ├───themes/
    │       │   └───index.kss
    │       ├───kvs.env
    │       └───kvs.mod
    ├───RunBundle.ksm
    └───Tasksfile.ksm
    ```

* ### GameBasic

    ``` text
    MyApplication/
    ├───KBuild/
    │   ├───App/
    │   │   ├───Debug/ #Builded OutPuts
    │   │   │   ├───Darwin/
    │   │   │   ├───Droid/
    │   │   │   ├───KvSide/
    │   │   │   ├───UnixLike/
    │   │   │   ├───Webside/
    │   │   │   └───Windows/
    │   │   └───Release/ #Builded OutPuts
    │   │       ├───Darwin/
    │   │       ├───Droid/
    │   │       ├───UnixLike/
    │   │       ├───Webside/
    │   │       └───Windows/
    │   ├───Cache/
    │   └───Config/
    │       ├───Builder/
    │       │   └───Libraries.toml
    │       ├───Platforms/
    │       │   ├───Darwin/
    │       │   ├───Droid/
    │       │   ├───UnixLike/
    │       │   ├───Webside/
    │       │   └───Windows/
    │       └───builder.xml
    ├───KRun/
    │   ├───.KvSide/ #Runtime OutPut
    │   │   ├───Cache/
    │   │   ├───Config/
    │   │   └───Logcat/
    │   ├───Asset/
    │   │   ├───anims/
    │   │   ├───fonts/
    │   │   ├───sounds/
    │   │   ├───textures/
    │   │   │   ├───AppIcon.icnv
    │   │   │   └───StartTexture.tcnv
    │   │   └───kvs.mod
    │   ├───Data/
    │   │   ├───.KvSide/
    │   │   │   ├───Widvar.yaml
    │   │   │   └───Kvside.toml
    │   │   └───kvs.mod
    │   ├───Src/
    │   │   ├───artivities/
    │   │   │   ├───Mob.py
    │   │   │   ├───Main.py
    │   │   │   └───Player.py
    │   │   ├───external/
    │   │   ├───modules/
    │   │   ├───kvs.env
    │   │   └───kvs.mod
    │   └───UX/
    │       ├───external/
    │       ├───modules/
    │       ├───shaders/
    │       ├───templates/
    │       │   ├───Objects/
    │       │   │   ├───Mob.kiv
    │       │   │   └───Player.kiv
    │       │   ├───Events.kiv
    │       │   └───Scene.kiv
    │       ├───kvs.env
    │       └───kvs.mod
    ├───RunBundle.ksm
    └───Tasksfile.ksm
    ```
