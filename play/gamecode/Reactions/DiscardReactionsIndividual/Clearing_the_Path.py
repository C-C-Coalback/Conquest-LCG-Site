async def clearing_the_path(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if chosen_discard == int(primary_player.number):
        card = primary_player.get_card_in_discard(pos_discard)
        if card.get_faction() == "Astra Militarum" and card.get_card_type() == "Support":
            primary_player.add_to_hq(card)
            del primary_player.discard[pos_discard]
            self.delete_reaction()

