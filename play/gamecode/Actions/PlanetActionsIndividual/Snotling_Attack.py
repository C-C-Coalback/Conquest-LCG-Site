async def snotling_attack(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    primary_player.summon_token_at_planet("Snotlings", int(game_update_string[1]))
    self.action_object.misc_counter = self.action_object.misc_counter - 1
    if self.action_object.misc_counter == 0:
        primary_player.resolve_played_any_event()
        self.action_cleanup()

