"""
VENOM Token Verification System
Vérifie que les utilisateurs détiennent le minimum de tokens VENOM requis
"""

from solders.pubkey import Pubkey
from solana.rpc.api import Client
import os
from dotenv import load_dotenv

load_dotenv()

# Configuration
VENOM_TOKEN_MINT = os.getenv('VENOM_TOKEN_MINT', '')  # À configurer quand le token sera lancé
MINIMUM_TOKENS_REQUIRED = 10_000_000  # 10 millions de tokens minimum
SOLANA_RPC_URL = os.getenv('SOLANA_RPC_URL', 'https://api.mainnet-beta.solana.com')


class TokenVerifier:
    """Vérifie les holdings de tokens VENOM pour l'accès au bot"""

    def __init__(self):
        self.client = Client(SOLANA_RPC_URL)
        self.venom_mint = VENOM_TOKEN_MINT
        self.min_tokens = MINIMUM_TOKENS_REQUIRED

    def get_token_balance(self, wallet_address: str) -> float:
        """
        Récupère le solde de tokens VENOM d'un wallet

        Args:
            wallet_address: Adresse du wallet Solana

        Returns:
            float: Nombre de tokens détenus (avec décimales)
        """
        try:
            # Si le token n'est pas encore configuré, retourne 0
            if not self.venom_mint or self.venom_mint == '':
                print("[TOKEN VERIFIER] Token VENOM pas encore configuré")
                return 0

            # Convertir l'adresse en Pubkey
            wallet_pubkey = Pubkey.from_string(wallet_address)

            # Récupérer tous les comptes de tokens du wallet
            response = self.client.get_token_accounts_by_owner(
                wallet_pubkey,
                {"mint": Pubkey.from_string(self.venom_mint)}
            )

            if not response.value:
                # Aucun compte trouvé = 0 tokens
                return 0

            # Le wallet peut avoir plusieurs comptes de tokens, on fait la somme
            total_balance = 0
            for account in response.value:
                # Récupérer le solde du compte
                account_info = self.client.get_token_account_balance(account.pubkey)
                if account_info.value:
                    # ui_amount contient le montant avec les décimales déjà appliquées
                    total_balance += float(account_info.value.ui_amount or 0)

            return total_balance

        except Exception as e:
            print(f"[TOKEN VERIFIER ERROR] Erreur lors de la vérification: {str(e)}")
            return 0

    def has_access(self, wallet_address: str) -> tuple[bool, float]:
        """
        Vérifie si un wallet a accès au bot (détient assez de tokens)

        Args:
            wallet_address: Adresse du wallet Solana

        Returns:
            tuple[bool, float]: (a_acces, nombre_de_tokens)
        """
        balance = self.get_token_balance(wallet_address)
        has_access = balance >= self.min_tokens

        print(f"[TOKEN VERIFIER] Wallet {wallet_address[:8]}... | Balance: {balance:,.0f} | Requis: {self.min_tokens:,} | Accès: {has_access}")

        return has_access, balance

    def get_holder_info(self, wallet_address: str) -> dict:
        """
        Récupère les informations complètes sur le statut de holder

        Args:
            wallet_address: Adresse du wallet Solana

        Returns:
            dict: Informations sur le holder
        """
        has_access, balance = self.has_access(wallet_address)

        return {
            "is_holder": balance > 0,
            "has_access": has_access,
            "token_balance": balance,
            "minimum_required": self.min_tokens,
            "tokens_needed": max(0, self.min_tokens - balance),
            "token_configured": bool(self.venom_mint and self.venom_mint != '')
        }


# Instance globale
token_verifier = TokenVerifier()


def check_holder_access(wallet_address: str) -> bool:
    """
    Fonction helper pour vérifier rapidement l'accès

    Args:
        wallet_address: Adresse du wallet Solana

    Returns:
        bool: True si le wallet a accès, False sinon
    """
    has_access, _ = token_verifier.has_access(wallet_address)
    return has_access


def get_token_info(wallet_address: str) -> dict:
    """
    Fonction helper pour récupérer les infos de holding

    Args:
        wallet_address: Adresse du wallet Solana

    Returns:
        dict: Informations complètes sur le holder
    """
    return token_verifier.get_holder_info(wallet_address)
