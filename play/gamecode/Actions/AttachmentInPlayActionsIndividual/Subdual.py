async def subdual(self, name, game_update_string, primary_player, secondary_player, player_owning_card, other_player, card_chosen, planet_pos, unit_pos, attachment_pos):
    if card_chosen.name_owner == self.name_1:
        self.p1.deck.insert(0, card_chosen.get_name())
    else:
        self.p2.deck.insert(0, card_chosen.get_name())
    del player_owning_card.get_card_given_pos(planet_pos, unit_pos).get_attachments()[attachment_pos]
    primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
    primary_player.aiming_reticle_coords_hand = None
    self.action_cleanup()
