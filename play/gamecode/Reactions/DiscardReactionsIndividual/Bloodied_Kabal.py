async def bloodied_kabal(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if chosen_discard == int(primary_player.number):
        card = primary_player.get_card_in_discard(pos_discard)
        if card.get_card_type() == "Army":
            if card.check_for_a_trait("Kabalite"):
                primary_player.cards.append(card.get_name())
                del primary_player.discard[pos_discard]
                self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                self.delete_reaction()
