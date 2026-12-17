async def saint_erika(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if chosen_discard == int(primary_player.number):
        card = primary_player.get_card_in_discard(pos_discard)
        if card.get_name() in primary_player.cards_recently_discarded:
            if card.get_faction() == "Astra Militarum" and card.get_card_type() == "Army":
                if not card.check_for_a_trait("Elysia") and not card.check_for_a_trait("Saint"):
                    primary_player.cards.append(card.get_name())
                    del primary_player.discard[pos_discard]
                    self.delete_reaction()
