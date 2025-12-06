from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from .utils import trigger_integrations
from .serializers import DemoEventSerializer

from .models import RewardedWallet, EventLog, DemoEvent

@api_view(['GET'])
def get_demo_events(request):
    events = DemoEvent.objects.order_by('-timestamp')[:50]
    serializer = DemoEventSerializer(events, many=True)
    return Response(serializer.data)

@api_view(["POST"])
def record_event(request):
    data = request.data

    # Example: Save event to DB later
    print("⚡ Event received:", data)

    return Response({"message": "Event stored"})

@api_view(['POST'])
@permission_classes([AllowAny])  # Anyone can trigger mock events for testing
def mock_event(request):
    # Use first user in database as owner
    user = User.objects.first()
    if not user:
        return Response({"error": "No users exist"}, status=400)

    EventLog.objects.create(
        user_id=user.id,
        event_type="token_buy",
        data={"wallet": "0x123", "amount": 1000}
    )
    return Response({"message": "Mock event created"})
# Generate JWT tokens for a user
def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }


# -------------------------
# AUTH — REGISTER
# -------------------------
@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    username = request.data.get("username")
    email = request.data.get("email")
    password = request.data.get("password")

    if not username or not password:
        return Response({"error": "Username and password required"}, status=400)

    if User.objects.filter(username=username).exists():
        return Response({"error": "Username already exists"}, status=400)

    user = User.objects.create_user(username=username, email=email, password=password)

    return Response({"message": "User registered successfully"}, status=201)


# -------------------------
# AUTH — LOGIN
# -------------------------
@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    username = request.data.get("username")
    password = request.data.get("password")

    if not username or not password:
        return Response({"error": "Missing username or password"}, status=400)

    user = authenticate(username=username, password=password)

    if user is None:
        return Response({"error": "Invalid credentials"}, status=401)

    tokens = get_tokens_for_user(user)

    return Response({
        "message": "Login successful",
        "tokens": tokens,
        "username": user.username
    })


# -------------------------
# AIRDROP — ADD WALLET
# -------------------------
@api_view(['POST'])
@permission_classes([AllowAny])
def add_wallet(request):
    wallet = request.data.get('wallet')
    amount = request.data.get('amount')

    if not wallet or not amount:
        return Response({"error": "Missing wallet or amount"}, status=400)

    RewardedWallet.objects.create(wallet_address=wallet, amount=amount)

    # Trigger all integrations
    integration_results = trigger_integrations(wallet, amount)

    return Response({
        "message": "Wallet added successfully",
        "wallet": wallet,
        "amount": amount,
        "integration_results": integration_results
    }, status=201)

# -------------------------
# AIRDROP — LIST ALL WALLETS
# -------------------------
@api_view(['GET'])
@permission_classes([IsAuthenticated])  # Only logged-in users can view dashboard
def list_wallets(request):
    wallets = RewardedWallet.objects.all().order_by('-timestamp')

    data = [
        {
            "wallet": w.wallet_address,
            "amount": str(w.amount),
            "timestamp": w.timestamp
        }
        for w in wallets
    ]

    return Response(data, status=200)
