async def breach_and_clear_sacrifice(self, name, game_update_string, primary_player, secondary_player, player_owning_card, other_player, card_chosen, planet_pos, unit_pos, attachment_pos):
    if card_chosen.name_owner == primary_player.get_name_player():
        player_owning_card.sacrifice_attachment_from_pos(planet_pos, unit_pos, attachment_pos)
        self.action_object.action_chosen = "Breach and Clear 2"
