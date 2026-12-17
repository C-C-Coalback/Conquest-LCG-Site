async def warpstorm(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    for i in range(len(player_owning_card.headquarters)):
        if player_owning_card.headquarters[i].get_is_unit():
            if not player_owning_card.headquarters[i].get_attachments():
                if not player_owning_card.get_immune_to_enemy_events(planet_pos, i, power=True):
                    player_owning_card.assign_damage_to_pos(planet_pos, i, 2, by_enemy_unit=False)
    self.queue_special_damage_begins_sound()
    primary_player.resolve_played_any_event()
    self.action_cleanup()
