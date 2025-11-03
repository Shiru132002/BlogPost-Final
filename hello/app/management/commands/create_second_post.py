from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils.text import slugify
from app.models import BlogPost

class Command(BaseCommand):
    help = 'Creates a second sample blog post'

    def add_arguments(self, parser):
        parser.add_argument(
            '--author',
            type=str,
            help='Username or email of the author',
            default='admin'
        )

    def handle(self, *args, **options):
        author_identifier = options['author']
        
        # Get author
        try:
            try:
                author = User.objects.get(username=author_identifier)
            except User.DoesNotExist:
                author = User.objects.get(email=author_identifier)
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error getting user: {e}'))
            return

        # Check if we already have 2+ posts
        if BlogPost.objects.count() >= 2:
            self.stdout.write(self.style.WARNING('Already have 2 or more posts. Skipping.'))
            return

        # Create a second blog post about web development
        title = "Modern Web Development: Building Scalable Applications in 2025"
        slug = slugify(title)
        
        # Make slug unique if it already exists
        counter = 1
        original_slug = slug
        while BlogPost.objects.filter(slug=slug).exists():
            slug = f"{original_slug}-{counter}"
            counter += 1

        webdev_content = """Modern Web Development: Building Scalable Applications in 2025

The landscape of web development has transformed dramatically over the past few years. As we navigate through 2025, developers are leveraging new frameworks, tools, and methodologies to build applications that are faster, more scalable, and more user-friendly than ever before.

## The Current Tech Stack

### Frontend Frameworks

Modern web applications rely on powerful JavaScript frameworks:

- **React 19**: The latest version brings concurrent rendering and improved server components
- **Vue 3**: Composition API and better TypeScript support
- **Next.js 15**: Full-stack React framework with App Router and improved performance
- **Svelte**: Compile-time optimization for smaller bundle sizes

### Backend Technologies

Server-side development has also evolved:

- **Node.js**: Continues to dominate with improved performance and built-in support for modern JavaScript
- **Python/Django**: Robust framework for rapid development and scalability
- **Go**: Gaining popularity for microservices due to its performance
- **Rust**: Emerging as a choice for performance-critical applications

## Key Trends in 2025

### 1. Serverless Architecture

Serverless computing has become mainstream, offering:

- **Cost Efficiency**: Pay only for what you use
- **Automatic Scaling**: Handle traffic spikes effortlessly
- **Reduced Maintenance**: No server management required

Popular platforms like AWS Lambda, Vercel, and Netlify make serverless deployment straightforward.

### 2. Full-Stack TypeScript

TypeScript has become the de facto standard:

- **Type Safety**: Catch errors at compile time
- **Better IDE Support**: Enhanced autocomplete and refactoring
- **Improved Maintainability**: Easier to work with large codebases

### 3. Component-Driven Development

Modern UIs are built using reusable components:

- **Design Systems**: Consistent UI components across applications
- **Component Libraries**: Material-UI, Chakra UI, and Ant Design
- **Storybook**: Develop and test components in isolation

### 4. API-First Architecture

APIs have become the backbone of modern applications:

- **REST APIs**: Still widely used for their simplicity
- **GraphQL**: Flexible data fetching for complex applications
- **tRPC**: End-to-end typesafe APIs
- **gRPC**: High-performance RPC framework

## Building Scalable Applications

### Database Design

Choosing the right database is crucial:

- **PostgreSQL**: Reliable relational database with advanced features
- **MongoDB**: NoSQL for flexible document storage
- **Redis**: In-memory caching and session storage
- **Supabase/Firebase**: Backend-as-a-Service solutions

### Performance Optimization

Modern applications demand speed:

1. **Code Splitting**: Load only necessary code
2. **Lazy Loading**: Defer loading non-critical resources
3. **CDN Integration**: Distribute content globally
4. **Image Optimization**: Use modern formats like WebP and AVIF
5. **Caching Strategies**: Implement effective caching layers

### Security Best Practices

Security can't be an afterthought:

- **HTTPS Everywhere**: Encrypt all communications
- **Input Validation**: Sanitize all user inputs
- **Authentication**: Implement secure auth (JWT, OAuth)
- **Rate Limiting**: Protect against abuse
- **Dependency Management**: Keep dependencies updated

## Development Workflow

### Modern Tooling

Developers have access to powerful tools:

- **Git**: Version control is essential
- **Docker**: Containerize applications for consistency
- **CI/CD Pipelines**: Automated testing and deployment
- **VS Code**: The most popular editor with extensive extensions
- **GitHub Copilot**: AI-powered coding assistant

### Testing Strategies

Comprehensive testing ensures quality:

- **Unit Tests**: Test individual components
- **Integration Tests**: Test component interactions
- **E2E Tests**: Test complete user flows
- **Performance Tests**: Ensure applications meet performance requirements

## The Developer Experience

### Improved DX (Developer Experience)

Modern tools prioritize developer happiness:

- **Hot Module Replacement**: See changes instantly
- **TypeScript**: Better autocomplete and error catching
- **DevTools**: Powerful debugging tools
- **Documentation**: Comprehensive and accessible docs

### Learning Resources

The web development community continues to grow:

- **Documentation**: Official docs are better than ever
- **Video Tutorials**: YouTube, Udemy, and Pluralsight
- **Interactive Learning**: Codecademy, freeCodeCamp
- **Community**: Stack Overflow, Reddit, Discord communities

## Future Outlook

### Emerging Technologies

Keep an eye on:

- **WebAssembly**: High-performance web applications
- **Progressive Web Apps**: Native-like web experiences
- **Web3 Integration**: Blockchain and decentralized apps
- **AI Integration**: AI-powered features in applications

## Conclusion

Modern web development in 2025 is about building applications that are:

- **Fast**: Optimized for performance
- **Scalable**: Ready to handle growth
- **Secure**: Protecting user data
- **Maintainable**: Easy to update and extend
- **User-Friendly**: Excellent user experiences

Whether you're a beginner or an experienced developer, staying updated with modern practices and tools is essential. The web development ecosystem continues to evolve rapidly, offering exciting opportunities for those willing to learn and adapt.

The key to success in modern web development is building a solid foundation, staying curious, and continuously learning. The tools and frameworks may change, but the fundamentals of good software development remain constant."""

        try:
            post = BlogPost.objects.create(
                title=title,
                slug=slug,
                content=webdev_content,
                author=author,
                category="Technology",
                image_url="https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=1200&q=80"
            )
            self.stdout.write(
                self.style.SUCCESS(
                    f'Successfully created blog post: "{post.title}" (ID: {post.id})'
                )
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Error creating blog post: {e}')
            )

