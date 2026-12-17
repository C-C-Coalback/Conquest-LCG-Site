async def repair_bay(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard):
    if chosen_discard == int(primary_player.number):
        card = self.preloaded_find_card(primary_player.discard[pos_discard])
        if card.check_for_a_trait("Pilot") or card.check_for_a_trait("Drone"):
            primary_player.deck.insert(0, card.get_name())
            del primary_player.discard[pos_discard]
            self.action_cleanup()
