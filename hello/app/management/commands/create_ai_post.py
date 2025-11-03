from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils.text import slugify
from app.models import BlogPost

class Command(BaseCommand):
    help = 'Creates a sample blog post about the Future of AI'

    def add_arguments(self, parser):
        parser.add_argument(
            '--author',
            type=str,
            help='Username or email of the author (creates user if doesn\'t exist)',
            default='admin'
        )

    def handle(self, *args, **options):
        author_identifier = options['author']
        
        # Get or create author
        try:
            # Try to get user by username or email
            try:
                author = User.objects.get(username=author_identifier)
            except User.DoesNotExist:
                try:
                    author = User.objects.get(email=author_identifier)
                except User.DoesNotExist:
                    # Create a default user if none exists
                    author = User.objects.create_user(
                        username=author_identifier,
                        email=f'{author_identifier}@example.com',
                        password='temp123',
                        first_name='Admin'
                    )
                    self.stdout.write(self.style.SUCCESS(f'Created new user: {author.username}'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error getting/creating user: {e}'))
            return

        # Check if post already exists
        existing_post = BlogPost.objects.filter(title__icontains='Future of AI').first()
        if existing_post:
            self.stdout.write(self.style.WARNING(f'Post about "Future of AI" already exists (ID: {existing_post.id})'))
            update = input('Do you want to update it? (yes/no): ')
            if update.lower() != 'yes':
                self.stdout.write(self.style.WARNING('Skipping post creation.'))
                return
            existing_post.delete()

        # Create the blog post
        ai_content = """The Future of AI: Transforming Industries and Shaping Tomorrow

Artificial Intelligence has evolved from science fiction to reality, becoming one of the most transformative technologies of our time. As we stand on the brink of a new era, it's essential to explore what the future holds for AI and how it will reshape our world.

## The Current Landscape

Today, AI is already making significant impacts across various sectors:

- **Healthcare**: AI-powered diagnostic tools can detect diseases earlier and more accurately than ever before
- **Finance**: Algorithmic trading and fraud detection systems process millions of transactions in real-time
- **Education**: Personalized learning platforms adapt to individual student needs
- **Transportation**: Autonomous vehicles are becoming a reality, promising safer and more efficient travel

## What's Next: The Near Future

### 1. Generative AI Evolution

The rise of large language models and generative AI has democratized content creation. In the coming years, we'll see:

- **More Sophisticated Models**: Next-generation AI will understand context better and produce more accurate, nuanced outputs
- **Multimodal Capabilities**: AI systems that seamlessly combine text, images, audio, and video
- **Industry-Specific Solutions**: Tailored AI models for healthcare, legal, engineering, and other specialized fields

### 2. AI in Everyday Life

Soon, AI will become as ubiquitous as smartphones:

- **Smart Homes**: Fully integrated AI systems managing energy, security, and daily routines
- **Personal AI Assistants**: More capable assistants that understand context and anticipate needs
- **Enhanced Healthcare**: AI-powered wearable devices continuously monitoring health

### 3. Autonomous Systems

The automation revolution will accelerate:

- **Self-Driving Vehicles**: Fully autonomous cars, trucks, and delivery drones
- **Smart Cities**: AI managing traffic, utilities, and public services
- **Industrial Automation**: Fully autonomous factories with minimal human intervention

## Challenges and Considerations

As AI advances, we must address critical challenges:

### Ethical Concerns

- **Bias and Fairness**: Ensuring AI systems don't perpetuate existing inequalities
- **Privacy**: Balancing powerful AI capabilities with individual privacy rights
- **Transparency**: Making AI decision-making processes understandable and accountable

### Economic Impact

- **Job Displacement**: Some jobs will be automated, requiring workforce reskilling
- **Job Creation**: New roles will emerge that we can't yet imagine
- **Economic Inequality**: Ensuring AI benefits are distributed equitably

### Safety and Security

- **AI Safety**: Preventing AI systems from causing unintended harm
- **Cybersecurity**: Protecting AI systems from malicious attacks
- **Regulation**: Creating frameworks that enable innovation while protecting society

## Long-Term Vision: 2030 and Beyond

Looking ahead, we can envision:

1. **AGI (Artificial General Intelligence)**: AI systems that match or exceed human intelligence across all domains
2. **Human-AI Collaboration**: Seamless partnerships where humans and AI complement each other's strengths
3. **Scientific Breakthroughs**: AI accelerating discoveries in medicine, climate science, and physics
4. **Personalized Everything**: AI tailoring education, healthcare, entertainment, and services to individual preferences

## Preparing for the Future

To thrive in an AI-powered future:

- **Embrace Lifelong Learning**: Continuously update skills and knowledge
- **Focus on Human-Centric Skills**: Creativity, empathy, critical thinking, and collaboration
- **Understand AI Basics**: Even non-technical professionals should understand AI's capabilities and limitations
- **Advocate for Ethical AI**: Support responsible AI development and regulation

## Conclusion

The future of AI is both exciting and uncertain. While AI promises to solve complex problems and improve quality of life, we must navigate its challenges thoughtfully. The key is developing AI that augments human capabilities rather than replacing human value.

As we move forward, collaboration between technologists, policymakers, ethicists, and society at large will be crucial in shaping an AI future that benefits everyone. The decisions we make today about AI development, regulation, and education will determine what kind of world we'll inhabit tomorrow.

The future of AI is not predetermined—it's something we're creating together, one innovation, one policy decision, and one ethical choice at a time."""

        title = "The Future of AI: Transforming Industries and Shaping Tomorrow"
        slug = slugify(title)
        
        # Make slug unique if it already exists
        counter = 1
        original_slug = slug
        while BlogPost.objects.filter(slug=slug).exists():
            slug = f"{original_slug}-{counter}"
            counter += 1
        
        try:
            post = BlogPost.objects.create(
                title=title,
                slug=slug,
                content=ai_content,
                author=author,
                category="Technology",
                image_url="https://images.unsplash.com/photo-1485827404703-89b55fcc595e?w=1200&q=80"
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

