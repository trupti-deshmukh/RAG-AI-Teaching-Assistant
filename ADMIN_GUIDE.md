# Admin Panel Documentation

## 📊 Admin Dashboard Overview

The admin panel is a comprehensive management system for the RAG AI Teaching Assistant. Access it by logging in as an admin user and visiting `/admin`.

## 🔐 Admin Features

### 1. User Management

#### View Users
- See all registered users in a sortable table
- Display: ID, Name, Email, Role, Questions Asked, Join Date

#### Add New User
- Create account manually without signup form
- Set user role (Admin/Regular User)
- Password is securely hashed

#### Edit User
- Modify user information
- Toggle admin status
- Update profile details

#### Delete User
- Permanently remove user account
- All associated conversations are deleted
- Action is logged in admin logs

#### User Statistics
- Total Users: Count of all registered users
- Active Users: Users with conversations
- Admin Count: Number of admin users

### 2. Conversation Logs

#### Browse Conversations
- View all user questions and AI answers
- Filter by user or date
- Search conversation content
- See timestamp and duration

#### Export Data
- Export conversations to CSV format
- Download for analysis or backup
- Includes user names and timestamps

#### Database Management
- View conversation preview
- Delete specific conversations
- Check conversation quality

### 3. Content Management

#### Course Content
- View all uploaded lectures
- Manage video chunks and embeddings
- Update lecture metadata
- Track processing status

#### Lecture Management
- Add new course materials
- Edit lecture information
- Delete outdated content
- Monitor chunk count and duration

#### Upload Status
- See processing progress
- Check embedding generation
- View any errors or issues
- Verify content availability

### 4. System Settings

#### Ollama Configuration
- API Endpoint URL
- Embedding model selection
- LLM model selection
- Top K retrieval parameter

#### Security Settings
- Flask secret key management
- Password hashing options
- Email verification settings
- HTTPS configuration

#### System Notifications
- Email notifications settings
- Daily report scheduling
- Alert thresholds
- Log retention policies

#### Feature Management
- Enable/disable registration
- Email verification requirement
- Password reset functionality
- API access control

### 5. Analytics & Reports

#### System Statistics
- Total conversations count
- Today's conversations
- Average questions per user
- Average response time
- System success rate
- System uptime percentage

#### Charts (Placeholder)
- Questions over time (timeline graph)
- User activity distribution
- Peak usage hours
- Model performance metrics

#### Top Questions
- Most frequently asked questions
- Success rate per question
- Trending topics
- User engagement metrics

#### System Health
- API response times
- Error rates
- Database size
- Storage usage
- Cache efficiency

## 🎯 Tab Navigation

### Users Tab
```
[Click] Users Tab
  → View all users
  → Statistics cards (Total, Active, Admins)
  → User management table
  → Add User button
```

### Conversations Tab
```
[Click] Conversations Tab
  → Conversation statistics
  → Search and filter controls
  → Conversations table
  → Export CSV button
```

### Content Tab
```
[Click] Content Tab
  → Course content statistics
  → Lecture cards grid
  → Upload content button
  → Manage lectures
```

### Settings Tab
```
[Click] Settings Tab
  → System Configuration
    - Ollama settings
    - Model selection
    - API tuning
  → Security Settings
    - Secret key
    - Password hashing
    - Verification options
  → Notifications
    - Email settings
    - Report scheduling
  → Save Settings button
```

### Analytics Tab
```
[Click] Analytics Tab
  → Key metrics cards
  → Performance charts
  → Top questions table
  → Usage patterns
  → System health status
```

## 📋 Data Management

### Bulk Operations
- Select multiple users
- Delete multiple conversations
- Archive old data
- Export by date range

### Filters & Search
- Search by name/email
- Filter by role
- Filter by date range
- Filter by activity level

### Sorting
- Sort by name (A-Z)
- Sort by date (newest/oldest)
- Sort by activity (most/least)
- Sort by role

## 🔑 Security & Permissions

### Admin-Only Access
- Admin dashboard requires login
- Admin role verification on each request
- All actions logged with admin ID and timestamp

### Action Logging
```
AdminLog Entry:
- Admin ID: Who performed action
- Action: CREATE_USER, DELETE_USER, etc.
- Description: Details of action
- Timestamp: When it happened
```

### Audit Trail
- All admin actions recorded
- View action history
- Track user modifications
- Monitor sensitive operations

## ⚠️ Important Notes

### Password Changes
- Current method: SHA256 hashing
- Recommended: bcrypt hashing
- Always use HTTPS in production

### Data Privacy
- Admins can see all conversations
- Consider privacy implications
- Implement data retention policies
- Regular backups recommended

### System Performance
- Large conversation tables may slow queries
- Archive old data regularly
- Monitor database size
- Optimize indexes as needed

## 🚀 Best Practices

1. **Regular Backups**
   - Backup database weekly
   - Store in secure location
   - Test restore procedures

2. **User Management**
   - Review users monthly
   - Remove inactive accounts
   - Update admin list quarterly

3. **Content Maintenance**
   - Update course materials regularly
   - Remove outdated content
   - Verify embeddings quality

4. **Security**
   - Change secret key regularly
   - Monitor admin access
   - Review audit logs weekly
   - Update dependencies

5. **Performance**
   - Archive old conversations
   - Optimize database queries
   - Monitor system health
   - Adjust settings as needed

## 🔧 Troubleshooting

### Can't Access Admin Dashboard
- Verify admin role is enabled
- Check login credentials
- Clear browser cache
- Check URL is `/admin`

### Data Not Showing
- Refresh page
- Check database connection
- Verify SQL query permissions
- Check for database locks

### Settings Not Saving
- Verify form submission
- Check browser console for errors
- Verify admin permissions
- Check server logs

### Slow Performance
- Archive old conversations
- Run database optimization
- Check server resources
- Increase timeout values

## 📈 Metrics Explained

**Average Questions/User**: Total questions ÷ Number of users

**Success Rate**: Successful answers ÷ Total questions × 100

**Response Time**: Average time to generate answer in milliseconds

**System Uptime**: Percentage of time system is operational

## 🎓 Admin Responsibilities

1. Monitor system health
2. Manage user accounts
3. Review analytics and reports
4. Update system settings
5. Backup and archive data
6. Handle user support
7. Maintain security
8. Document changes

---

For more help, see DATABASE_SCHEMA.md and SETUP_GUIDE.md
