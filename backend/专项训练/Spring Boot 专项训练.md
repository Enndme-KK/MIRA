# Spring Boot 专项训练 40 道单选题（含答案+解析）
## 第 1 题
Spring Boot 核心特性中，用于快速整合第三方依赖的是（）
A. 自动配置
B. 起步依赖（Starter）
C. 内嵌服务器
D. 配置文件

**答案：B**
**解析**：起步依赖（Starter）将常用依赖打包，无需手动管理版本，快速整合框架。

---

## 第 2 题
Spring Boot 官方推荐的默认配置文件格式是（）
A. application.properties
B. application.yml
C. config.xml
D. beans.json

**答案：B**
**解析**：Spring Boot 2.4+ 推荐 `application.yml`，结构清晰、支持层级。

---

## 第 3 题
Spring Boot 项目启动的核心注解是（）
A. @RestController
B. @Configuration
C. @SpringBootApplication
D. @ComponentScan

**答案：C**
**解析**：`@SpringBootApplication` 整合了配置、自动配置、包扫描三大注解。

---

## 第 4 题
Spring Boot 内嵌的默认 Web 服务器是（）
A. Tomcat
B. Jetty
C. Undertow
D. WebLogic

**答案：A**
**解析**：默认内嵌 **Tomcat**，轻量稳定，开箱即用。

---

## 第 5 题
在 Spring Boot 中，定义 REST 接口的注解是（）
A. @Controller
B. @RestController
C. @Service
D. @Repository

**答案：B**
**解析**：`@RestController` = `@Controller` + `@ResponseBody`，直接返回 JSON。

---

## 第 6 题
接收 GET 请求参数，绑定到方法参数的注解是（）
A. @RequestBody
B. @RequestParam
C. @PathVariable
D. @RequestHeader

**答案：B**
**解析**：`@RequestParam` 接收 URL 中的 `?key=value` 参数。

---

## 第 7 题
接收 URL 路径变量（如 /user/{id}）的注解是（）
A. @PathVariable
B. @RequestParam
C. @RequestBody
D. @PathParam

**答案：A**
**解析**：`@PathVariable` 绑定路径中的占位符参数。

---

## 第 8 题
接收 POST JSON 格式参数的注解是（）
A. @RequestParam
B. @RequestBody
C. @ResponseBody
D. @RequestHeader

**答案：B**
**解析**：`@RequestBody` 接收 JSON 并自动封装为 Java 对象。

---

## 第 9 题
Spring Boot 项目默认启动端口是（）
A. 80
B. 8080
C. 8888
D. 9090

**答案：B**
**解析**：默认端口 **8080**，可在配置文件中修改 `server.port`。

---

## 第 10 题
修改 Spring Boot 启动端口，正确配置是（）
A. server.port=8090
B. spring.port=8090
C. boot.port=8090
D. port=8090

**答案：A**
**解析**：端口配置项为 `server.port`。

---

## 第 11 题
Spring Boot 中用于业务逻辑层的注解是（）
A. @Controller
B. @Service
C. @Repository
D. @Component

**答案：B**
**解析**：`@Service` 标记业务逻辑层，语义化注解。

---

## 第 12 题
Spring Boot 中数据访问层（DAO）注解是（）
A. @Repository
B. @Service
C. @Mapper
D. @Component

**答案：A**
**解析**：`@Repository` 标记数据访问层，自动异常转换。

---

## 第 13 题
Spring 依赖注入（装配 Bean）的注解是（）
A. @Autowired
B. @Resource
C. @Inject
D. @Value

**答案：A**
**解析**：`@Autowired` 是 Spring 原生注解，按类型自动注入。

---

## 第 14 题
从配置文件读取属性值的注解是（）
A. @Autowired
B. @Value
C. @Configuration
D. @PropertySource

**答案：B**
**解析**：`@Value("${key}")` 读取配置文件中的值。

---

## 第 15 题
Spring Boot 整合 MyBatis 时，扫描 Mapper 接口的注解是（）
A. @MapperScan
B. @Mapper
C. @Repository
D. @ComponentScan

**答案：A**
**解析**：启动类加 `@MapperScan("包路径")` 批量扫描所有 Mapper。

---

## 第 16 题
Spring Boot 多环境配置文件命名规范是（）
A. application-dev.yml
B. applicationTest.yml
C. config-prod.yml
D. boot-dev.yml

**答案：A**
**解析**：格式：`application-{环境}.yml`，如 dev、test、prod。

---

## 第 17 题
指定 Spring Boot 运行环境（如 dev）的配置是（）
A. spring.profiles.active=dev
B. spring.env=dev
C. boot.profile=dev
D. active.profile=dev

**答案：A**
**解析**：通过 `spring.profiles.active` 激活指定环境配置。

---

## 第 18 题
Spring Boot 中事务管理的注解是（）
A. @Transactional
B. @Service
C. @Async
D. @Cacheable

**答案：A**
**解析**：`@Transactional` 开启声明式事务，异常自动回滚。

---

## 第 19 题
Spring Boot 静态资源（html/js/css）默认存放目录是（）
A. resources/static
B. resources/java
C. resources/config
D. webapp

**答案：A**
**解析**：默认静态资源路径：`/static`、`/public`、`/resources`、`/META-INF/resources`。

---

## 第 20 题
Spring Boot 定时任务的开启注解是（）
A. @EnableScheduling
B. @Scheduled
C. @Async
D. @EnableAsync

**答案：A**
**解析**：启动类加 `@EnableScheduling` 开启定时任务功能。

---

## 第 21 题
定义定时任务执行规则的注解是（）
A. @Scheduled
B. @EnableScheduling
C. @Timer
D. @Task

**答案：A**
**解析**：`@Scheduled(cron = "表达式")` 标记定时执行方法。

---

## 第 22 题
Spring Boot 异步方法的开启注解是（）
A. @EnableAsync
B. @Async
C. @Scheduled
D. @Transactional

**答案：A**
**解析**：启动类加 `@EnableAsync` 开启异步调用。

---

## 第 23 题
标记方法为异步执行的注解是（）
A. @Async
B. @EnableAsync
C. @Thread
D. @Executor

**答案：A**
**解析**：`@Async` 标记方法，Spring 自动创建线程异步执行。

---

## 第 24 题
Spring Boot 全局异常处理的核心注解是（）
A. @RestControllerAdvice
B. @ExceptionHandler
C. @ControllerAdvice
D. A+B

**答案：D**
**解析**：`@RestControllerAdvice` + `@ExceptionHandler` 实现全局异常捕获。

---

## 第 25 题
Spring Boot 项目打包成可运行文件格式是（）
A. jar
B. war
C. zip
D. exe

**答案：A**
**解析**：Spring Boot 推荐打包 **可执行 JAR**，内嵌服务器，一键运行。

---

## 第 26 题
Spring Boot 中 Redis 缓存核心注解是（）
A. @Cacheable
B. @CacheEvict
C. @CachePut
D. @EnableCaching

**答案：A**
**解析**：`@Cacheable` 查询时自动缓存结果。

---

## 第 27 题
Spring Boot 日志默认实现框架是（）
A. Logback
B. Log4j2
C. JUL
D. Log4j

**答案：A**
**解析**：默认使用 **Logback**，性能最优。

---

## 第 28 题
Spring Boot 中跨域请求处理的注解是（）
A. @CrossOrigin
B. @RequestMapping
C. @GetMapping
D. @ResponseStatus

**答案：A**
**解析**：`@CrossOrigin` 解决前端跨域请求问题。

---

## 第 29 题
Spring Boot 配置文件中，配置数据库连接信息的前缀是（）
A. spring.datasource
B. spring.jdbc
C. spring.db
D. spring.mysql

**答案：A**
**解析**：数据源统一前缀 `spring.datasource.url/username/password`。

---

## 第 30 题
Spring Boot 中，将类注册为 Bean 的注解是（）
A. @Component
B. @Configuration
C. @Bean
D. @Service

**答案：C**
**解析**：`@Bean` 用在配置类方法上，将返回对象注册为 Spring Bean。

---

## 第 31 题
Spring Boot 自动配置原理依赖的注解是（）
A. @Conditional
B. @Configuration
C. @EnableAutoConfiguration
D. @ComponentScan

**答案：C**
**解析**：`@EnableAutoConfiguration` 开启自动配置，加载 META-INF 配置。

---

## 第 32 题
Spring Boot 测试类核心注解是（）
A. @SpringBootTest
B. @Test
C. @RunWith
D. @AutoConfigureMockMvc

**答案：A**
**解析**：`@SpringBootTest` 启动 Spring 上下文进行集成测试。

---

## 第 33 题
Spring Boot 中文件上传大小限制配置项是（）
A. spring.servlet.multipart.max-file-size
B. spring.upload.max-size
C. boot.file.size
D. server.upload.size

**答案：A**
**解析**：通过 `multipart` 配置限制上传文件大小。

---

## 第 34 题
Spring Boot 中，请求映射注解 @RequestMapping 的简化 GET 注解是（）
A. @GetMapping
B. @PostMapping
C. @PutMapping
D. @DeleteMapping

**答案：A**
**解析**：`@GetMapping` 是处理 GET 请求的简化注解。

---

## 第 35 题
Spring Boot 关闭特定自动配置的属性是（）
A. spring.autoconfigure.exclude
B. spring.boot.disable
C. spring.config.exclude
D. spring.auto.disable

**答案：A**
**解析**：使用 `exclude` 属性排除不需要的自动配置类。

---

## 第 36 题
Spring Boot 中，用于响应状态码设置的注解是（）
A. @ResponseStatus
B. @ResponseBody
C. @RequestParam
D. @ResponseHeader

**答案：A**
**解析**：`@ResponseStatus` 自定义响应 HTTP 状态码。

---

## 第 37 题
Spring Boot 整合 JPA 时，Repository 继承的接口是（）
A. JpaRepository
B. CrudRepository
C. MyBatisRepository
D. BaseDao

**答案：A**
**解析**：`JpaRepository` 提供基础增删改查分页方法。

---

## 第 38 题
Spring Boot 项目启动方式，不推荐的是（）
A. 直接运行 main 方法
B. java -jar 命令
C. 部署到外部 Tomcat
D. 双击 class 文件

**答案：D**
**解析**：Spring Boot 依赖上下文环境，不能直接运行 class 文件。

---

## 第 39 题
Spring Boot 中，获取运行环境信息的接口是（）
A. Environment
B. ApplicationContext
C. BeanFactory
D. ResourceLoader

**答案：A**
**解析**：`Environment` 接口获取配置、环境变量等信息。

---

## 第 40 题
Spring Boot 核心优势不包括（）
A. 简化配置
B. 手写大量 XML
C. 内嵌服务器
D. 自动配置

**答案：B**
**解析**：Spring Boot 目的是**减少 XML 配置**，B 明显错误。

---
