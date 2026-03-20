# Requirement to Code Generator

AI 驱动的代码生成器，根据需求描述自动生成完整代码。

## 功能

- 📝 输入需求描述
- 🎯 自动生成代码
- 🧪 生成测试用例
- 📄 生成文档
- 🔄 多语言支持（Python, JS, Go, Java）
- ✨ 智能代码补全

## 安装

```bash
# 通过 ClawHub 安装
clawdhub install requirement-to-code

# 或直接使用
python3 requirement_to_code.py
```

## 使用方法

### 1. 从需求生成代码

```bash
# 基本用法
./requirement_to_code.py generate -t "创建一个 REST API 用户管理系统" -l python

# 指定框架
./requirement_to_code.py generate -t "使用 FastAPI 创建 API" -l python -f fastapi

# 生成测试
./requirement_to_code.py generate -t "创建一个 React 组件" -l javascript -f react --tests

# 生成完整项目
./requirement_to_code.py generate -t "创建一个用户认证系统" -l python --full-project
```

### 2. 生成示例代码

```bash
# Python Flask 示例
./requirement_to_code.py generate -t "创建一个 Flask REST API" -l python -f flask -o user_api.py

# Node.js Express 示例
./requirement_to_code.py generate -t "创建一个 Express API" -l javascript -f express -o user_api.js

# Go Gin 示例
./requirement_to_code.py generate -t "创建一个 Go API" -l go -f gin -o user_api.go
```

### 3. 生成完整项目

```bash
# 创建完整的 Web 应用
./requirement_to_code.py generate -t "创建一个用户管理系统" -l python --full-project --template web-app

# 创建 CLI 工具
./requirement_to_code.py generate -t "创建一个命令行工具" -l python -f click --full-project --template cli-tool

# 创建 API 服务
./requirement_to_code.py generate -t "创建一个 REST API 服务" -l nodejs -f express --full-project --template api-service
```

### 4. 生成文档

```bash
# 生成 README
./requirement_to_code.py generate -t "创建一个 Python 库" -l python --docs

# 生成 API 文档
./requirement_to_code.py generate -t "创建一个 API 服务" -l python --api-docs

# 生成使用教程
./requirement_to_code.py generate -t "创建一个 Web 应用" -l javascript --tutorial
```

### 5. 交互式生成

```bash
# 交互式模式
./requirement_to_code.py generate -i

# 分步生成
./requirement_to_code.py generate -t "创建一个用户登录功能" -l python --interactive
```

## 生成的示例

### Python Flask REST API

```python
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# 用户数据（实际应用中使用数据库）
users = []

@app.route('/api/users', methods=['GET'])
def get_users():
    """获取所有用户"""
    return jsonify(users)

@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """获取单个用户"""
    user = next((u for u in users if u['id'] == user_id), None)
    if user:
        return jsonify(user)
    return jsonify({'error': 'User not found'}), 404

@app.route('/api/users', methods=['POST'])
def create_user():
    """创建新用户"""
    data = request.get_json()
    
    # 验证必填字段
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({'error': 'Name and email are required'}), 400
    
    # 检查邮箱是否已存在
    if any(u['email'] == data['email'] for u in users):
        return jsonify({'error': 'Email already exists'}), 400
    
    # 创建用户
    user = {
        'id': len(users) + 1,
        'name': data['name'],
        'email': data['email'],
        'created_at': datetime.now().isoformat()
    }
    
    users.append(user)
    return jsonify(user), 201

@app.route('/api/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """更新用户信息"""
    user = next((u for u in users if u['id'] == user_id), None)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    data = request.get_json()
    
    # 更新用户信息
    if 'name' in data:
        user['name'] = data['name']
    if 'email' in data:
        user['email'] = data['email']
    
    return jsonify(user)

@app.route('/api/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """删除用户"""
    global users
    users = [u for u in users if u['id'] != user_id]
    return jsonify({'message': 'User deleted'}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
```

### React 组件

```jsx
import React, { useState, useEffect } from 'react';
import axios from 'axios';

const UserList = () => {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchUsers();
  }, []);

  const fetchUsers = async () => {
    try {
      const response = await axios.get('/api/users');
      setUsers(response.data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching users:', error);
      setLoading(false);
    }
  };

  const handleDelete = async (userId) => {
    try {
      await axios.delete(`/api/users/${userId}`);
      fetchUsers(); // 重新获取数据
    } catch (error) {
      console.error('Error deleting user:', error);
    }
  };

  if (loading) {
    return <div>Loading users...</div>;
  }

  return (
    <div className="user-list">
      <h1>用户管理</h1>
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>姓名</th>
            <th>邮箱</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          {users.map(user => (
            <tr key={user.id}>
              <td>{user.id}</td>
              <td>{user.name}</td>
              <td>{user.email}</td>
              <td>
                <button onClick={() => handleDelete(user.id)}>删除</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default UserList;
```

### Go Gin API

```go
package main

import (
	"net/http"
	"time"

	"github.com/gin-gonic/gin"
)

type User struct {
	ID        int       `json:"id"`
	Name      string    `json:"name"`
	Email     string    `json:"email"`
	CreatedAt time.Time `json:"created_at"`
}

var users []User

func main() {
	r := gin.Default()

	// 获取所有用户
	r.GET("/api/users", func(c *gin.Context) {
		c.JSON(http.StatusOK, users)
	})

	// 获取单个用户
	r.GET("/api/users/:id", func(c *gin.Context) {
		id := c.Param("id")
		var user User
		for _, u := range users {
			if u.ID == id {
				user = u
				break
			}
		}
		if user.ID == 0 {
			c.JSON(http.StatusNotFound, gin.H{"error": "User not found"})
			return
		}
		c.JSON(http.StatusOK, user)
	})

	// 创建用户
	r.POST("/api/users", func(c *gin.Context) {
		var user User
		if err := c.ShouldBindJSON(&user); err != nil {
			c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
			return
		}

		user.ID = len(users) + 1
		user.CreatedAt = time.Now()
		users = append(users, user)

		c.JSON(http.StatusCreated, user)
	})

	// 更新用户
	r.PUT("/api/users/:id", func(c *gin.Context) {
		id := c.Param("id")
		var userData map[string]interface{}
		if err := c.ShouldBindJSON(&userData); err != nil {
			c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
			return
		}

		for i, u := range users {
			if u.ID == id {
				if name, ok := userData["name"].(string); ok {
					users[i].Name = name
				}
				if email, ok := userData["email"].(string); ok {
					users[i].Email = email
				}
				c.JSON(http.StatusOK, users[i])
				return
			}
		}

		c.JSON(http.StatusNotFound, gin.H{"error": "User not found"})
	})

	// 删除用户
	r.DELETE("/api/users/:id", func(c *gin.Context) {
		id := c.Param("id")
		for i, u := range users {
			if u.ID == id {
				users = append(users[:i], users[i+1:]...)
				c.JSON(http.StatusOK, gin.H{"message": "User deleted"})
				return
			}
		}

		c.JSON(http.StatusNotFound, gin.H{"error": "User not found"})
	})

	r.Run(":5000")
}
```

## 支持的框架

### 后端框架
- ✅ Flask (Python)
- ✅ FastAPI (Python)
- ✅ Django (Python)
- ✅ Express (Node.js)
- ✅ NestJS (Node.js)
- ✅ Gin (Go)
- ✅ Echo (Go)
- ✅ Spring Boot (Java)
- ✅ Rails (Ruby)

### 前端框架
- ✅ React
- ✅ Vue.js
- ✅ Angular
- ✅ Next.js
- ✅ Nuxt.js
- ✅ Svelte

### 工具类型
- ✅ CLI 工具
- ✅ Web 应用
- ✅ API 服务
- ✅ 库/包
- ✅ 数据处理脚本

## 输入格式

### 自然语言输入
```
创建一个用户登录功能，包括：
- 用户名和密码验证
- JWT 认证
- 登录/登出
```

### 需求文档
```
需求：创建一个 REST API

功能需求：
1. GET /api/users - 获取所有用户
2. GET /api/users/:id - 获取单个用户
3. POST /api/users - 创建用户
4. PUT /api/users/:id - 更新用户
5. DELETE /api/users/:id - 删除用户

技术要求：
- 使用 FastAPI 框架
- 支持 JSON 数据
- 错误处理
- 数据验证
```

### 代码片段
```
基于以下代码创建一个用户管理模块：

<code>
class UserManager:
    def __init__(self):
        self.users = []
</code>

需要添加：
- 添加用户方法
- 删除用户方法
- 查找用户方法
- 更新用户方法
```

## 高级功能

### 1. 代码审查

```bash
# 生成代码后进行审查
./requirement_to_code.py generate -t "创建 API" -l python --review
```

### 2. 安全检查

```bash
# 生成安全代码
./requirement_to_code.py generate -t "创建用户登录" -l python --security
```

### 3. 性能优化

```bash
# 生成优化代码
./requirement_to_code.py generate -t "创建 API" -l python --optimize
```

### 4. 多文件生成

```bash
# 生成完整项目结构
./requirement_to_code.py generate -t "创建 Web 应用" -l javascript --multi-file
```

### 5. 版本控制

```bash
# 生成带版本控制的代码
./requirement_to_code.py generate -t "创建库" -l python --versioning
```

## 代码质量

### 最佳实践

1. **代码风格**
   - 遵循 PEP 8 (Python)
   - 遵循 Airbnb (JavaScript)
   - 遵循 Google Style (Go)

2. **错误处理**
   - 完整的错误捕获
   - 友好的错误消息
   - 适当的 HTTP 状态码

3. **数据验证**
   - 输入验证
   - 数据类型检查
   - 业务逻辑验证

4. **安全考虑**
   - SQL 注入防护
   - XSS 防护
   - CSRF 防护
   - 认证和授权

5. **性能优化**
   - 高效的数据结构
   - 数据库索引
   - 缓存策略
   - 异步处理

## 示例项目结构

### Web 应用

```
user-management/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── users.py
│   │   └── auth.py
│   ├── services/
│   │   ├── user_service.py
│   │   └── auth_service.py
│   └── utils/
│       ├── database.py
│       └── helpers.py
├── tests/
│   ├── __init__.py
│   ├── test_users.py
│   └── test_auth.py
├── requirements.txt
├── .env.example
├── README.md
└── Dockerfile
```

### CLI 工具

```
user-cli/
├── user_cli/
│   ├── __init__.py
│   ├── main.py
│   ├── commands/
│   │   ├── __init__.py
│   │   ├── create.py
│   │   ├── list.py
│   │   ├── delete.py
│   │   └── update.py
│   └── utils/
│       ├── validator.py
│       └── printer.py
├── setup.py
├── README.md
└── tests/
    └── test_commands.py
```

## 依赖

- `openai` - OpenAI API (GPT-4)
- `anthropic` - Claude API
- `transformers` - 本地模型
- `python-dotenv` - 环境变量

**安装依赖**:
```bash
# 使用 OpenAI
pip3 install openai python-dotenv

# 使用 Claude
pip3 install anthropic python-dotenv

# 使用本地模型
pip3 install transformers torch
```

## 配置

### .env 配置

```bash
# OpenAI 配置
OPENAI_API_KEY=sk-xxxxx
OPENAI_MODEL=gpt-4

# Claude 配置
ANTHROPIC_API_KEY=sk-ant-xxxxx

# 本地模型配置
LOCAL_MODEL_PATH=./models
LOCAL_MODEL_NAME=gpt-4
```

## 限制

- ⚠️ **需要 API Key** - 使用 OpenAI/Claude
- ⚠️ **复杂项目限制** - 超过 500 行代码可能需要多轮生成
- ⚠️ **上下文限制** - 输入长度限制
- ⚠️ **实时更新** - 不支持实时数据

## 示例

### 完整工作流

```bash
# 1. 创建项目
./requirement_to_code.py generate -t "创建一个用户管理系统" -l python --full-project

# 2. 进入项目
cd user-management

# 3. 查看生成的内容
ls -la

# 4. 安装依赖
pip install -r requirements.txt

# 5. 运行项目
python app/main.py

# 6. 测试 API
curl http://localhost:5000/api/users
```

### 交互式生成

```bash
# 交互式模式
./requirement_to_code.py generate -i

# 输入：
> 需求：创建一个用户登录功能
> 框架选择：FastAPI
> 生成测试：是
> 生成文档：是
```

## 常见问题

### API Key 问题
```bash
# 设置环境变量
export OPENAI_API_KEY=sk-xxxxx

# 或在 .env 文件中配置
echo "OPENAI_API_KEY=sk-xxxxx" >> .env
```

### 代码质量问题
- 检查生成的代码
- 手动优化关键部分
- 使用 Code Formatter 优化

### 大项目处理
- 分模块生成
- 使用 Git 管理代码
- 逐步集成

## 许可证

MIT License

## 支持

- 问题反馈: https://github.com/yourusername/requirement-to-code/issues
- 文档: https://docs.example.com/requirement-to-code
- 邮件: support@example.com

## 更新日志

### v1.0.0 (2026-03-20)
- ✨ 初始版本发布
- ✅ 支持多框架
- ✅ 智能代码生成
- ✅ 自动测试生成
- ✅ 文档生成

---

**现在就开始根据需求生成代码吧！** 🎯
